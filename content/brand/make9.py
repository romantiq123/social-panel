import sys
sys.path.insert(0, '/home/claude/carousel')
import builtins
_p = builtins.print; builtins.print = lambda *a, **k: None
from make3 import *  # noqa
from make7 import card  # noqa
builtins.print = _p
O = '/home/claude/carousel/out9'
import os; os.makedirs(O + '/matin4', exist_ok=True)
C, G = CREAM, GOLD_L
# NB3 photos → 1080x1350
for i in range(4):
    Image.open(f'/home/claude/nb3/{i}.png').convert('RGB').resize((W, H), Image.LANCZOS).save(f'{O}/nb{i}.jpg', quality=93)
card([('Сырға салу', pf(96, 700), INK), ('\n', pf(10), INK), ('шақыру мәтіні', pf(84, 500, True), GREEN_A)],
     'Сақтап қойыңыз', 'ДАЙЫН ҮЛГІ', O + '/t1.jpg', dark=False)
card([('Тойға ең көп', pf(88, 700), C), ('\n', pf(10), C), ('кім кешігеді?', pf(88, 500, True), G)],
     'Құдалар · Достар · Нағашылар', 'СҰРАҚ', O + '/t2.jpg')
card([('Алтын той', pf(96, 700), INK), ('\n', pf(10), INK), ('50 жылдық мерейтой', pf(76, 500, True), GREEN_A)],
     'Шақыру мәтіні — сақтап қойыңыз', 'ДАЙЫН ҮЛГІ', O + '/t3.jpg', dark=False)
T = 6; P = O + '/matin4/slide{}.jpg'
Image.open(f'{O}/nb2.jpg').save(P.format(1), quality=93)
template('Сырға салу', 'Құрметті ағайын-туыс, дос-жарандар! Сіздерді ұлымыз [есімі] мен болашақ келініміз [есімі] сырға салу рәсіміне арналған ақ дастарханымыздың қадірлі қонағы болуға шақырамыз!', 2, T, P.format(2))
template('Келін түсіру', 'Құрметті ағайын-туыс, дос-жарандар! Сіздерді ұлымыз [есімі] мен келініміз [есімі] келін түсіру тойына арналған салтанатты ақ дастарханымыздың қадірлі қонағы болуға шақырамыз!', 3, T, P.format(3))
template('Алтын той', 'Құрметті ағайын-туыс! Сіздерді атамыз [есімі] мен әжеміз [есімі] отау құрғанына 50 жыл толуына арналған алтын тойдың қадірлі қонағы болуға шақырамыз!', 4, T, P.format(4))
template('Туған күн', 'Құрметті достар! Сіздерді [есімі] туған күніне арналған кешіміздің қадірлі қонағы болуға шақырамыз!', 5, T, P.format(5))
cta([('Мәтін дайын —', pf(76, 700), C), ('\n', pf(10), C), ('енді әдемілейік', pf(76, 500, True), G)],
    ['Фото, музыка, 2ГИС картасы', '«Келемін / келе алмаймын» түймесі', 'Сол күні дайын', 'Төлем — көрген соң'],
    'Сілтеме профильде', 6, T, 'ШАҚЫРУ', P.format(6))
print('ok9')
