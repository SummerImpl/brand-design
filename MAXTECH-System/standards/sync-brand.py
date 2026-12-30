"""将设计参数中的语义颜色写入离线原型。使用 --check 只校验，不修改文件。"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STANDARD = ROOT / 'MAXTECH-System' / 'standards'
PAGES = ('MAXTECH-System/MAXTECH-Review.html', 'MAXTECH-System/MAXTECH-Devices.html',
         'MAXTECH-States/MAXTECH-States.html', 'MAXTECH-Icons/MAXTECH-Icons.html')
BEGIN = '/* MAXTECH 语义色起点 */'
END = '/* MAXTECH 语义色终点 */'


def palette(color, dark):
    result = {'action': color['primary'], 'action-hover': color['primaryHover']}
    scheme = color['dark'] if dark else color
    for key in ('navigation', 'selected', 'link', 'data', 'variance', 'varianceBg'):
        result[key] = scheme[key]
    for state in color['states']:
        pair = state['dark'] if dark else state
        result[state['role']] = pair['text']
        result[state['role']+'Bg'] = pair['bg']
    return result


def variables(selector, values):
    lines = [selector+'{']
    for key, value in values.items():
        if not re.fullmatch('#[0-9a-fA-F]{6}', value):
            raise ValueError('无效的颜色值 '+key)
        name = re.sub('[A-Z]',lambda m:'-'+m[0].lower(),key)
        lines.append('  --cip-color-'+name+':'+value+';')
    return '\n'.join(lines+['}'])


def sync(check):
    tokens = json.loads((STANDARD/'MAXTECH-design-tokens.json').read_text(encoding='utf-8-sig'))
    color = tokens['color']
    light = palette(color, False)
    css = '\n'.join((BEGIN,variables(':root', light),variables('.dark', palette(color, True)),END))
    changed = []
    for name in PAGES:
        path = ROOT/name
        raw = path.read_bytes()
        old = raw.decode('utf8').replace('\r\n','\n')
        if old.count(BEGIN)!=1 or old.count(END)!=1:
            raise ValueError('缺少唯一的配色区块 '+name)
        text = old[:old.index(BEGIN)]+css+old[old.index(END)+len(END):]
        for role in ('action','navigation','link','data','variance'):
            text = re.sub('(<span data-swatch="'+role+'">)#[0-9a-fA-F]{6}',lambda m:m[1]+light[role],text)
        if name.endswith('Devices.html'):
            states = json.dumps(tokens['shipmentStatus'], ensure_ascii=False, separators=(',', ':'))
            valid = {item['role'] for item in color['states']}
            if not set(tokens['shipmentStatus'].values()) <= valid:
                raise ValueError('存在未定义的状态颜色')
            text, count = re.subn(r'const shipmentStatus=.*?;', lambda _: 'const shipmentStatus='+states+';', text)
            if count != 1:
                raise ValueError('运单状态映射缺失或重复')
        if text != old:
            changed.append(name)
            if not check:
                if b'\r\n' in raw:
                    text=text.replace('\n','\r\n')
                path.write_bytes(text.encode('utf8'))
    if changed and check:
        raise SystemExit('待同步的原型：'+'、'.join(changed))
    print('已同步 '+str(len(changed))+' 个文件' if changed else '四份离线原型与语义色参数一致')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    sync(parser.parse_args().check)
