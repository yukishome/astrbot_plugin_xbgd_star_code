"""本地花卉配方。每行依次为子代、亲本一、亲本二、子代品质。"""
import json
import re
import unicodedata
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("flowers.json").read_text("utf-8"))
ALIASES = {"马齿苋":"大花马齿苋", "太阳花":"大花马齿苋", "月季花":"月季",
           "小雏菊":"雏菊", "百合花":"百合", "風鈴草":"风铃草", "風铃草":"风铃草",
           "向日葵花":"向日葵", "紫羅蘭":"紫罗兰", "炽霞大花马齿苋":"大花马齿苋","黑绒紫罗兰":"紫罗兰","香槟雏菊":"雏菊", "风铃花":"风铃草",
           "百子蓮":"百子莲", "雛菊":"雏菊", "馬齒莧":"大花马齿苋"}
NAMES = {name:family for family,rows in DATA.items() for row in rows for name in row[:3]}
NAMES.update({key:key for key in DATA})
NAMES.update(ALIASES)
FLOWER = re.compile("|".join(map(re.escape, sorted(NAMES,key=len,reverse=True))))
BREED = re.compile(r"杂交|雜交|自交|配方|配色|培育|繁育|繁殖|育种|育花|图鉴|配种|花谱|花表|合成|亲本|亲代|怎么.{0,3}[配种出养]|如何.{0,3}[配种出养]")
TRADE = re.compile(r"星空码|星球码|寄售|蹲|格连|商店|求购|收购|哪[里儿]买|哪里有卖|价格|多少钱|有货|卖价")
GENERAL = re.compile(r"花[卉朵种色]?怎么杂交|花卉|花朵|花种|花谱|花色|花的?杂交|杂交花|花怎么配|鲜花|花图鉴|花如何|花怎么|花配方|花配种")
ROOT = Path(__file__).with_name("flower_cards")


def match_flowers(text, bare=True):
    text = re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))
    if not text or TRADE.search(text) or re.search(r"https?://", text):
        return []
    intent = BREED.search(text)
    matches = list(FLOWER.finditer(text))
    families = list(dict.fromkeys(NAMES[m[0]] for m in matches))
    if families:
        if not intent:
            if not bare:
                return []
            other = FLOWER.sub("", text)
            if re.sub(r"请问|请查|帮忙|发一下|给个|来个|想知道|麻烦|帮我|给我|想看|看一下|看看|来一张|查一下|查查|查询|我要|还有|以及|的|图|和|与|呢|吧|呀|啊|花|色|[、,。?!~+及红黄蓝白绿紫黑青粉橙金]", "", other):
                return []
        return families if len(families) <= 3 else ["总览"]
    if (intent and GENERAL.search(text)) or text in ("花", "花卉", "花谱", "杂交", "花卉列表", "花图鉴"):
        return ["总览"]
    return []
