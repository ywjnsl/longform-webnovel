import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from chapter_length import validate_slice,check_chapter
from unittest.mock import Mock
P={'storyMode':'serial','targetChapterChars':2500}
class LengthTests(unittest.TestCase):
 def test_not_ready(self):
    for n in [635,2399,2400,2499]:
        s='字。'*n
        with self.assertRaises(ValueError):validate_slice(P,s,s,'')
 def test_window(self):
    for n in [2400,2487,2500,2600]:validate_slice(P,'字。'*2700,'字。'*n,'字。'*(2700-n))
    for n in [2399,2601]:
        with self.assertRaises(ValueError):validate_slice(P,'字。'*2700,'字。'*n,'字。'*(2700-n))
 def test_end(self):
    s='一。'*635
    validate_slice(P,s,s,'','volume','全卷主线收束')
    for a,b in [('volume',''),('event','告一段落'),(None,'略')]:
        with self.assertRaises(ValueError):validate_slice(P,s,s,'',a,b)
    with self.assertRaises(ValueError):validate_slice(P,s+'别。',s,'别。','volume','末章')
 def test_final_count(self):
    f=Mock();f.read_text.return_value='字。'*2399
    with self.assertRaisesRegex(ValueError,'minimum 2400'):check_chapter(Path(__file__).parent,P,8,f)
    check_chapter(Path(__file__).parent,{'storyMode':'fanqie-short-story'},8,f)

 def test_cadence_quotes(self):
    from prose_lint import analyze
    text='抬手。\n\n“好。”\n\n所以才要问。\n他走了。\n“再会。”\n所以我点头。'
    finding=next(x for x in analyze(text,[])['findings'] if x['code']=='cadence-packaging')
    self.assertEqual(len(finding['evidence']),2)
    self.assertTrue(all(q in text for q in finding['evidence']))
 def test_ordinary_final_does_not_override_target(self):
    from chapter_cut import suggest_cut
    for n in (635,2399,2499):
        self.assertIsNone(suggest_cut('字。'*n,final=True)['cutPoint'])
    with self.assertRaises(ValueError):suggest_cut('字。'*635,ending='book')
