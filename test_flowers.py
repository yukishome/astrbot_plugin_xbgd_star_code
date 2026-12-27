from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import Mock
from .flowers import DATA, ROOT, match_flowers
from .main import XbgdStarCodePlugin, Comp


class FlowerTests(IsolatedAsyncioTestCase):
    def test_catalog(self):
        for family, rows in DATA.items():
            assert (ROOT / (family + '.png')).is_file()
            for row in rows:
                for name in row[:3]:
                    self.assertEqual(match_flowers(name), [family])
                    self.assertEqual(match_flowers(name+'怎么杂交'), [family])
        for text in ['帮我蹲一下月季', '月季星空码', '寄售百合', '百合多少钱', '我今天买了月季']:
            self.assertEqual(match_flowers(text), [])
        self.assertEqual(match_flowers('花怎么杂交'), ['总览'])
        self.assertEqual(match_flowers('月季',False), [])
        self.assertEqual(match_flowers('黑绒紫罗兰怎么配'), ['紫罗兰'])

    async def test_event(self):
        p=XbgdStarCodePlugin.__new__(XbgdStarCodePlugin)
        p.config={}
        parts=[Comp.Plain('月季和百合怎么配')]
        e=SimpleNamespace(get_messages=lambda:parts,get_self_id=lambda:'456',
            get_sender_id=lambda:'123',is_private_chat=lambda:False,
            stop_event=Mock(),should_call_llm=Mock(),chain_result=lambda c:c)
        async def send():
            return [item async for item in p.flower_query(e)]
        self.assertEqual(await send(),[])
        parts.insert(0,Comp.At(qq='789'))
        self.assertEqual(await send(),[])
        parts[0]=Comp.At(qq='456')
        result=await send()
        self.assertEqual(len(result[0]),2)
        e.stop_event.assert_called_once()
        e.should_call_llm.assert_called_once_with(True)
        e.is_private_chat=lambda:True
        self.assertEqual(await send(),[])
