import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import story_memory as sm
import draft_checkpoint as dc


class StoryMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'book'
        self.put('project.json',dict(title='旧城',lastCommittedChapter=7,storyMode='serial'))
        self.put('canon/story-contract.md','旧城约定')
        self.put('canon/laws.md','一次只能开一扇门')
        self.put('canon/timeline.md','第1章，阿姐捡到铜铃。\n第2章，收起铜铃。')
        self.put('planning/current-arc.md','阿姐回到城楼。')
        self.put('cast/sister/state.json',dict(id='sister',memory=[dict(chapter=1,event='捡铜铃')],knownFacts=['看见旧船'],secrets=['藏信']))
        self.put('cast/guest/state.json',dict(id='guest',name='老七'))
        self.put('state/story-state.json',dict(asOfChapter=7,characters=[dict(id='sister',name='许晴')],worldChanges=['第1章，铜铃有裂纹']))
        self.put('state/rewards.json',dict(asOfChapter=7,beats=[dict(chapter=6,status='delivered',payoff='找到门',setupChapters=[2])]))
        self.put('state/threads.json',dict(asOfChapter=7,threads=[dict(id='boat',status='advanced',question='船主何在？',openedChapter=1,lastAdvancedChapter=7)]))
        self.put('state/decisions.json',dict(decisions=[dict(status='confirmed',decision='冬日'),dict(status='pending',decision='夏日')]))
        self.put('state/cast-arcs.json',dict(asOfChapter=7,characters=[]))
        self.put('.webnovel/memory/settings.json',dict(aliases={'sister':['阿姐']},topics={'物件':{'铜铃':['旧铃']}}))
        for n in range(1,8):
            self.put(f'chapters/第{n:04d}章-旧城.txt',{1:'许晴道：“铜铃是我捡的。”',2:'旧铃挂回了门上。',7:'阿姐朝旧铃伸手。\n\n“你听见了吗？”'}.get(n,f'小雨落在第{n}扇窗上。'))
        self.put('staging/chapters/第0008章-测试.txt','未提交的谣言')
        self.put('chapters/第0008章-测试.txt','超前的章节')
        body=(self.root/'chapters/第0007章-旧城.txt').read_text('utf8')
        for name,s in [('head',body),('tail','待接尾稿'),('source',body+'待接尾稿')]:self.put(name,s)
        dc.save(self.root,7,*(self.root/x for x in ['source','head','tail']))

    def put(self,path,x):
        p=self.root/path
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False),'utf8')

    def prepare(self,**kwargs):
        return sm.prepare(self.root,**kwargs)

    def confirm(self):
        return sm.confirm(self.root,'铃在门上，尚未知道船主是谁','你听见了吗',1,'铜铃是我捡的')

    def test_sources_and_index(self):
        result=self.prepare()
        self.assertEqual(result['recent'],[3,4,5,6,7]);self.assertIn(1,result['related'])
        m=sm.folder(self.root);idx=sm.load_json(m/'index.json')
        self.assertEqual(idx['postings']['物件/铜铃'],[1,2,7])
        self.assertEqual(idx['postings']['人物/sister'],[1,7])
        self.assertIn('裂纹',idx['chapters']['1']['worldChanges'][0]);self.assertIn('铜铃',idx['chapters']['1']['evidence']['物件/铜铃'][0]['quote'])
        self.assertNotIn('8',idx['chapters']);self.assertNotIn('待接尾稿',str(idx))
        text=(m/'brief.md').read_text('utf8')
        for s in ['待接尾稿','冬日','船主何在','找到门','本人私密','藏信','看见旧船']:self.assertIn(s,text)
        for s in ['夏日','未提交的谣言','超前的章节']:self.assertNotIn(s,text)
        self.assertIn('一次只能开一扇门',sm.reading(self.root,rules=True))
        self.assertIn('第3章',sm.reading(self.root));self.assertNotIn('第2章',sm.reading(self.root))
        with self.assertRaises(ValueError):sm.reading(self.root,8)

    def test_world_pages_stay_out_of_default_reading_and_prose_evidence(self):
        self.put('canon/world.md', '北境有一处旧渡口')
        self.put('canon/world/geography.md', '西岸旧道可绕行。')
        secret = '船主其实从未离城。'
        self.put('canon/world/mysteries.md', secret)
        self.prepare()
        self.assertIn('北境有一处旧渡口', sm.reading(self.root, rules=True))
        self.assertNotIn('canon/world/mysteries.md', sm.current(self.root)[0]['inputs'])
        with self.assertRaisesRegex(ValueError, '未纳入'):
            sm.reading(self.root, world='mysteries')
        self.prepare(world=['geography', 'mysteries'])
        self.assertEqual(sm.reading(self.root, world='mysteries'), secret)
        self.assertNotIn(secret, sm.reading(self.root, rules=True))
        for path in ('brief.md', 'index.json', 'context.json'):
            self.assertNotIn(secret, (sm.folder(self.root) / path).read_text('utf8'))
        with self.assertRaises(ValueError):
            sm.confirm(self.root, '这是幕后真相而非原文', '你听见了吗', 1, secret)

    def test_world_page_scope_and_staleness(self):
        self.put('canon/world/factions.md', '渡口由行会掌管。')
        self.prepare(world=['factions'])
        self.confirm()
        self.put('canon/world/history.md', '十年前这里还是一片滩涂。')
        self.put('staging/canon/world/factions.md', '尚未入库。')
        sm.require_context(self.root, 8)
        self.assertEqual(sm.reading(self.root, world='factions'), '渡口由行会掌管。')
        self.put('canon/world/factions.md', '渡口已经易主。')
        with self.assertRaisesRegex(ValueError, '失效'):
            sm.require_context(self.root, 8)
        with self.assertRaises(FileNotFoundError):
            self.prepare(world=['society'])
        with self.assertRaisesRegex(ValueError, '未知世界分册'):
            self.prepare(world=['../laws'])

    def test_time_table_and_world_records_keep_sources_separate(self):
        self.put('canon/timeline.md', '''第一章，河面结冰。
| 故事时间 | 章号 | 事件 | 影响 |
|---|---:|---|---|
| 初九 | 第0002章 | 旧渡口停航 | 商队改道 |
| 初十 | 2 | 水位上涨 | 船工放假 |
| 来年 | 8 | 超前消息 | 不得引用 |
''')
        self.put('state/story-state.json', dict(asOfChapter=7,
            worldChanges=['第0002章，船工放假。', '第8章，超前消息。'],
            readerKnowledge=['第2章，岸边有人说船沉了。']))
        result = self.prepare(focus=['旧渡口'], limit=1)
        self.assertEqual(result['related'], [2])
        idx = sm.load_json(sm.folder(self.root) / 'index.json')
        self.assertIn('河面结冰', idx['chapters']['1']['summary'])
        self.assertIn('水位上涨', idx['chapters']['2']['summary'])
        self.assertEqual(idx['recordPostings']['检索/旧渡口'], [2])
        self.assertFalse(idx['postings']['检索/旧渡口'])
        text = (sm.folder(self.root) / 'brief.md').read_text('utf8')
        world, reader = text.split('## 读者看到的线索与说法')
        self.assertIn('已记录的局势变化', world)
        self.assertIn('船工放假', world)
        self.assertNotIn('船沉了', world)
        self.assertIn('岸边有人说船沉了', reader)
        self.assertNotIn('超前消息', text)
        with self.assertRaises(ValueError):
            sm.confirm(self.root, '时间线不是已发表的原句', '你听见了吗', 2, '旧渡口停航')

    def test_personal_memories_keep_their_owner_and_are_not_quotes(self):
        self.put('cast/sister/state.json', dict(id='sister', memory=[
            dict(chapter=1, event='以为他不要铜铃了'), dict(chapter=7, event='想把铃还回去'),
            '旧记录没有章号', dict(chapter=8, event='尚未发生的重逢')]))
        self.put('cast/guest/state.json', dict(id='guest', name='老七', memory=[
            dict(chapter=1, event='认定她借了就不还')]))
        self.prepare(cast=['guest'])
        text = (sm.folder(self.root)/'brief.md').read_text('utf8')
        sister = text.split('](../../cast/sister/state.json)', 1)[1].split('\n##', 1)[0]
        guest = text.split('](../../cast/guest/state.json)', 1)[1].split('\n##', 1)[0]
        self.assertIn('非正文引文', sister)
        self.assertIn('第1章《旧城》', sister)
        self.assertIn('想把铃还回去', sister)
        self.assertNotIn('认定她借了就不还', sister)
        self.assertIn('认定她借了就不还', guest)
        self.assertNotIn('以为他不要铜铃了', guest)
        self.assertNotIn('尚未发生的重逢', text)
        self.assertNotIn('旧记录没有章号', text)
        with self.assertRaises(ValueError):
            sm.confirm(self.root, '两人对旧事看法不同', '你听见了吗', 1, '以为他不要铜铃了')
        self.confirm()
        sm.require_context(self.root, 8, ['sister', 'guest'])

    def test_memory_priority_uses_source_order_not_list_order(self):
        items = [dict(chapter=4, event='第四扇窗'), dict(chapter=3, event='第三扇窗')]
        for memory in (items, list(reversed(items)), [items[0]] * 5 + items[1:]):
            self.put('cast/guest/state.json', dict(id='guest', name='老七', memory=memory))
            result = self.prepare(cast=['guest'], recent=3)
            self.assertLess(result['related'].index(3), result['related'].index(4))
        self.assertEqual(self.prepare(cast=['guest'], recent=3, include=[4], limit=1)['related'], [4])
        text = (sm.folder(self.root)/'brief.md').read_text('utf8')
        self.assertNotIn('第三扇窗', text)
        self.assertEqual(text.count('第四扇窗'), 1)

    def test_unsourced_memories_do_not_create_chapter_links(self):
        card = dict(memory=['旧事', {}, dict(chapter=True), dict(chapter=[]), dict(chapter=8)])
        self.assertEqual(sm.sourced_memories(card, {1: {}, 2: {}}), {})

    def test_focus_and_manual_inclusion(self):
        self.assertEqual(self.prepare(recent=3,focus=['第4扇窗'],limit=1)['related'],[4])
        self.assertEqual(self.prepare(recent=3,include=[3],limit=1)['related'],[3])
        with self.assertRaises(ValueError):self.prepare(include=[8])
        with self.assertRaises(ValueError):self.prepare(recent=1)

    def test_archive_matches_are_separate_from_prose(self):
        self.put('sessions/chapter-0002.md','借视来自铜铃。')
        self.prepare(focus=['借视'])
        idx=sm.load_json(sm.folder(self.root)/'index.json')
        self.assertEqual(idx['recordPostings']['检索/借视'],[2])
        self.assertEqual(idx['postings']['检索/借视'],[])
        with self.assertRaises(ValueError):sm.confirm(self.root,'铜铃没有发出声音','你听见了吗',2,'借视来自铜铃')

    def test_without_glossary(self):
        self.put('.webnovel/memory/settings.json',{})
        self.prepare();idx=sm.load_json(sm.folder(self.root)/'index.json')
        self.assertIn('物件候选/铜铃',idx['postings'])

    def test_missing_and_invented_evidence_block(self):
        with self.assertRaises(ValueError):sm.require_context(self.root,8)
        self.prepare()
        with self.assertRaises(ValueError):sm.require_context(self.root,8)
        with self.assertRaises(ValueError):sm.confirm(self.root,'铃声没有停下来','你听见了吗',1,'凭空编的原句')
        with self.assertRaises(ValueError):sm.confirm(self.root,'铃声没有停下来','不存在的末句',1,'铜铃是我捡的')
        self.confirm();sm.require_context(self.root,8,['sister'])
        with self.assertRaises(ValueError):sm.require_context(self.root,8,['guest'])
        self.prepare(cast=['guest']);
        with self.assertRaises(ValueError):sm.require_context(self.root,8)
        self.confirm();sm.require_context(self.root,8,['guest'])

    def test_changed_sources_and_scope(self):
        for file in ['canon/laws.md','cast/sister/state.json','chapters/第0002章-旧城.txt','planning/current-arc.md','sessions/chapter-0003.md','.webnovel/memory/brief.md','.webnovel/memory/index.json']:
            self.prepare();self.confirm()
            self.put(file,{'name':'改名'} if file.endswith('.json') else '这是变更后的新版本。')
            with self.assertRaises(ValueError,msg=file):sm.require_context(self.root,8)

    def test_tail_and_pending_slice(self):
        self.prepare();self.confirm()
        (self.root/'drafts/continuations/after-0008').mkdir()
        sm.require_context(self.root,8)
        self.put('drafts/continuations/after-0007/tail-working.md','改变了待接尾稿')
        with self.assertRaises(ValueError):sm.require_context(self.root,8)

    def test_unchanged_prepare_preserves_review(self):
        self.prepare();self.confirm();self.prepare();sm.require_context(self.root,8)
        self.prepare(recent=4)
        with self.assertRaises(ValueError):sm.require_context(self.root,8)

    def test_revision_first_and_other_modes(self):
        sm.require_context(self.root,7)
        self.put('project.json',dict(storyMode='serial',lastCommittedChapter=0));sm.require_context(self.root,1)
        self.put('project.json',dict(storyMode='novella',lastCommittedChapter=7));sm.require_context(self.root,8)

    def test_short_history_and_no_old_chapter(self):
        for key in ['story-state','cast-arcs','rewards','threads']:
            self.put('state/'+key+'.json',dict(asOfChapter=2))
        self.put('project.json',dict(storyMode='serial',title='旧城',lastCommittedChapter=2))
        text='旧铃挂回了门上。'
        for name,s in [('head',text),('tail',''),('source',text)]:self.put(name,s)
        dc.save(self.root,2,*(self.root/x for x in ['source','head','tail']))
        m=self.prepare();self.assertEqual(m['recent'],[1,2]);self.assertFalse(m['related'])
        sm.confirm(self.root,'铜铃已经挂在门上','旧铃挂回了门上');sm.require_context(self.root,3)

    def test_incomplete_history(self):
        self.put('chapters/第0001章-重复.txt','另一章')
        with self.assertRaises(ValueError):self.prepare()
