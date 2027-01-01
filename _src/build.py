import json,os,shutil,html,re,glob
import data_ru,data_uz
BASE="https://musiqabozor.uz"; OUT="dist"; DATE="2027-01-02"
PHONE="+998938778181"; PHONE_H="+998 93 877 81 81"; TG="https://t.me/Scene_uz"
FORM="https://formsubmit.co/ajax/ecd414cfa1018c61a0552f787f755735"
METRIKA=""          # номер счётчика Яндекс.Метрики
VERIFY=[]           # <meta> подтверждения Google / Яндекс
INDEXNOW="b7d1f0a93c5e4286a1f47e90d2c86b35"
LIST=json.load(open("listings.json",encoding="utf-8"))
e=lambda s:html.escape(s,quote=True)
T={
"ru":dict(h="/",sell="/prodat/",buy="/kupit/",tips="/sovety/",about="/o-proekte/",priv="/konfidencialnost/",adsu="/obyavleniya/",D=data_ru,
 n_sell="Продать",n_buy="Купить",n_tips="Советы",n_about="О проекте",n_ads="Объявления",call="Позвонить",
 t_home="Купить и продать б/у музыкальные инструменты в Ташкенте",d_home="MusiqaBozor: продажа и покупка б/у музыкальных инструментов в Ташкенте. Пианино, гитары, синтезаторы, рубаб, дутар. Оставьте заявку бесплатно.",
 h1="Б/у музыкальные инструменты: продать и купить в Ташкенте",lead="Один инструмент пылится дома, другой кто-то ищет для учёбы. Мы выкупаем инструменты, публикуем объявления и помогаем найти нужный.",
 tag_s="Продаю",tag_s2="Есть инструмент, на котором больше не играют",tag_b="Ищу",tag_b2="Нужен подержанный инструмент под мой бюджет",
 cat="Что продают и покупают",how="Как это работает",
 how_s=[("Оставляете заявку","Инструмент, марка, состояние и телефон. Это бесплатно."),("Присылаете фото","В Telegram, по списку из заявки. Чем больше деталей, тем точнее разговор о цене."),("Выбираете: выкуп или объявление","Предложим цену, если готовы купить сами. Или опубликуем объявление и поищем покупателя. Условия называем до сделки.")],
 how_b=[("Пишете, что ищете","Инструмент, бюджет и для кого он: для ребёнка, для себя, для сцены."),("Подбираем варианты","Если подходящий инструмент есть среди заявок, сразу сообщим. Если нет, скажем честно."),("Смотрите и проверяете","Осмотр и проверка звука до оплаты. На сайте есть список, на что обратить внимание.")],
 f_h_s="Продать инструмент",f_h_b="Найти инструмент",f_mode="Что вы хотите сделать?",f_i="Инструмент",f_m="Марка и состояние",f_mph="Например: Yamaha F310, есть царапина",f_p="Цена, сумы",f_pph="Сколько хотите получить",f_w="Что ищете",f_wph="Например: гитара для ребёнка 9 лет",f_bu="Бюджет, сумы",f_buph="До какой суммы",f_n="Имя",f_t="Телефон",f_err="Проверьте номер телефона: нужно девять цифр после +998.",f_go_s="Отправить заявку на продажу",f_go_b="Отправить заявку на поиск",f_priv="Отправляя заявку, вы соглашаетесь с",f_privl="условиями обработки данных",f_ok="Заявка отправлена",f_ok_s="Теперь пришлите фото в Telegram, так мы быстрее обсудим цену.",f_ok_b="Мы свяжемся с вами по указанному номеру. Если есть фото нужной модели, пришлите его в Telegram.",f_tg="Открыть Telegram",f_fail="Не удалось отправить заявку. Напишите нам в Telegram, текст уже готов.",f_other="Другое",
 s_t="Продать {acc} б/у в Ташкенте",b_t="Купить {acc} б/у в Ташкенте",
 s_price="Что влияет на цену",s_send="Что прислать для оценки",b_check="Что проверить перед покупкой",b_tip="Совет",faq="Частые вопросы",also_s="Хотите купить, а не продать?",also_b="Хотите продать, а не купить?",other="Другие инструменты",read="Полезно прочитать",
 hub_s=("Продать музыкальный инструмент в Ташкенте","Можем выкупить инструмент сами или опубликовать ваше объявление. Выберите, что продаёте: на каждой странице написано, от чего зависит цена и какие фото прислать.","Продать музыкальный инструмент б/у в Ташкенте","Продать б/у музыкальный инструмент в Ташкенте: пианино, гитару, синтезатор, барабаны, скрипку. Что влияет на цену, какие фото нужны. Заявка бесплатно."),
 hub_b=("Купить б/у музыкальный инструмент в Ташкенте","Выберите инструмент. На каждой странице есть список проверок, который пригодится при осмотре, где бы вы ни покупали.","Купить б/у музыкальный инструмент в Ташкенте","Купить б/у музыкальный инструмент в Ташкенте: что проверить перед покупкой пианино, гитары, синтезатора, скрипки. Оставьте заявку на поиск."),
 hub_t=("Советы покупателям и продавцам","Коротко о цене, фото, проверке и безопасной сделке.","Советы: как купить и продать инструмент с рук","Как оценить, сфотографировать, проверить и безопасно купить или продать подержанный музыкальный инструмент."),
 faq_home=[("Вы сами покупаете инструменты?","Да, если инструмент нам подходит и мы сошлись в цене. Если нет, можем опубликовать объявление о нём на сайте."),("Сколько стоит оставить заявку?","Нисколько. Заявка на продажу и на поиск бесплатная. Условия сделки обсуждаем до неё."),("Можно оставить заявку не из Ташкента?","Да. Укажите город в заявке, и мы вместе решим, как организовать осмотр и доставку."),("Какие инструменты можно предложить?","Клавишные, струнные, ударные, духовые, национальные инструменты и звуковое оборудование. Если сомневаетесь, выберите «Другое»."),("Я покупаю первый инструмент. С чего начать?","Прочитайте список проверок на странице нужного инструмента и, если можно, возьмите на осмотр человека, который умеет играть.")],
 ab=("О проекте MusiqaBozor",["MusiqaBozor помогает инструментам переходить от тех, кто больше не играет, к тем, кто хочет начать. Мы выкупаем подержанные инструменты в Ташкенте, публикуем объявления владельцев и принимаем заявки на поиск.","Проект создала музыкальная школа «Сцена». Каждый день мы видим обе стороны: одни ученики ищут первый инструмент, у других старый стоит без дела."],"Контакты","Телефон","Telegram","Заявки принимаем каждый день, с 8:00 до 22:00.","О проекте и контакты","MusiqaBozor — проект музыкальной школы «Сцена» в Ташкенте: помогаем продать и найти б/у музыкальные инструменты. Телефон и Telegram."),
 pr=("Обработка данных",[("Что мы собираем","Имя, телефон и сведения об инструменте, которые вы сами указали в заявке, а также страницу, с которой она отправлена."),("Зачем","Чтобы связаться с вами и помочь продать или найти инструмент."),("Как передаётся заявка","Заявка приходит нам на электронную почту через сервис FormSubmit. Ваш номер не публикуется на сайте."),("Как удалить данные",f"Напишите в Telegram или позвоните по номеру {PHONE_H}, и мы удалим вашу заявку.")],"Какие данные собирает MusiqaBozor, зачем они нужны и как попросить их удалить."),
 foot="Подержанные музыкальные инструменты в Ташкенте",proj="Проект музыкальной школы",proj2="«Сцена»",
 ads=("Объявления","Инструменты, которые сейчас продаются.","Б/у музыкальные инструменты: объявления в Ташкенте","Подержанные музыкальные инструменты в продаже в Ташкенте."),sum="сум",nf=("Такой страницы нет","Возможно, адрес изменился. Начните с главной.","На главную"),crumb="Главная",other_lang="O'zbekcha",
 msg_s="Здравствуйте! Хочу продать инструмент",msg_b="Здравствуйте! Ищу б/у инструмент",les="Инструмент уже есть, но играть пока не умеете? В школе «Сцена» первый урок бесплатный."),
"uz":dict(h="/uz/",sell="/uz/sotish/",buy="/uz/sotib-olish/",tips="/uz/maslahatlar/",about="/uz/loyiha-haqida/",priv="/uz/maxfiylik/",adsu="/uz/elonlar/",D=data_uz,
 n_sell="Sotish",n_buy="Sotib olish",n_tips="Maslahatlar",n_about="Loyiha",n_ads="E'lonlar",call="Qo'ng'iroq",
 t_home="Ishlatilgan musiqa asboblari: sotish va olish, Toshkent",d_home="MusiqaBozor: Toshkentda ishlatilgan musiqa asboblarini sotish va sotib olish. Pianino, gitara, sintezator, rubob, dutor. Bepul ariza qoldiring.",
 h1="Ishlatilgan musiqa asboblari: Toshkentda soting va toping",lead="Bir asbob uyda chang bosib yotibdi, boshqasini kimdir o'qish uchun izlayapti. Biz asboblarni sotib olamiz, e'lon joylaymiz va keraklisini topishga yordam beramiz.",
 tag_s="Sotaman",tag_s2="Endi hech kim chalmaydigan asbobim bor",tag_b="Olaman",tag_b2="Byudjetimga mos ishlatilgan asbob kerak",
 cat="Nimalar sotiladi va olinadi",how="Bu qanday ishlaydi",
 how_s=[("Ariza qoldirasiz","Asbob, markasi, holati va telefon. Bu bepul."),("Rasm yuborasiz","Telegram orqali, arizadagi ro'yxat bo'yicha. Tafsilot qancha ko'p bo'lsa, narx haqida gaplashish shuncha oson."),("Tanlaysiz: bizga sotish yoki e'lon","O'zimiz olishga tayyor bo'lsak, narx taklif qilamiz. Yoki e'lon joylab, xaridor izlaymiz. Shartlarni savdodan oldin aytamiz.")],
 how_b=[("Nima izlayotganingizni yozasiz","Asbob, byudjet va kim uchun: bola, o'zingiz yoki sahna uchun."),("Variant qidiramiz","Arizalar orasida mosi bo'lsa, darhol xabar beramiz. Bo'lmasa, ochiq aytamiz."),("Ko'rib, tekshirasiz","Ko'rik va ovozini tekshirish to'lovdan oldin. Nimaga qarash kerakligi saytda yozilgan.")],
 f_h_s="Asbobni sotish",f_h_b="Asbob topish",f_mode="Nima qilmoqchisiz?",f_i="Asbob",f_m="Markasi va holati",f_mph="Masalan: Yamaha F310, tirnalgan joyi bor",f_p="Narxi, so'm",f_pph="Qancha olmoqchisiz",f_w="Nima izlayapsiz",f_wph="Masalan: 9 yoshli bolaga gitara",f_bu="Byudjet, so'm",f_buph="Qaysi summagacha",f_n="Ism",f_t="Telefon",f_err="Telefon raqamini tekshiring: +998 dan keyin to'qqizta raqam kerak.",f_go_s="Sotish uchun ariza yuborish",f_go_b="Qidiruv uchun ariza yuborish",f_priv="Ariza yuborish orqali siz",f_privl="ma'lumotlarni qayta ishlash shartlariga rozilik bildirasiz",f_ok="Ariza yuborildi",f_ok_s="Endi rasmlarni Telegram orqali yuboring, narxni tezroq kelishamiz.",f_ok_b="Ko'rsatilgan raqam orqali bog'lanamiz. Kerakli model rasmi bo'lsa, Telegram orqali yuboring.",f_tg="Telegramni ochish",f_fail="Arizani yuborib bo'lmadi. Telegram orqali yozing, matn tayyor.",f_other="Boshqa",
 s_t="Toshkentda ishlatilgan {acc} sotish",b_t="Toshkentda ishlatilgan {gen} sotib olish",
 s_price="Narxga nima ta'sir qiladi",s_send="Baholash uchun nima yuborish kerak",b_check="Olishdan oldin nimani tekshirish kerak",b_tip="Maslahat",faq="Ko'p so'raladigan savollar",also_s="Sotish emas, olmoqchimisiz?",also_b="Olish emas, sotmoqchimisiz?",other="Boshqa asboblar",read="O'qish foydali",
 hub_s=("Toshkentda musiqa asbobini sotish","Asbobni o'zimiz sotib olishimiz yoki e'loningizni joylashimiz mumkin. Nima sotayotganingizni tanlang: har bir sahifada narx nimaga bog'liqligi va qanday rasm yuborish kerakligi yozilgan.","Toshkentda ishlatilgan musiqa asbobini sotish","Toshkentda ishlatilgan musiqa asbobini soting: pianino, gitara, sintezator, baraban, skripka. Narxga nima ta'sir qiladi, qanday rasm kerak. Ariza bepul."),
 hub_b=("Toshkentda ishlatilgan musiqa asbobini sotib olish","Asbobni tanlang. Har bir sahifada tekshiruv ro'yxati bor, u qayerdan olsangiz ham foydali.","Toshkentda ishlatilgan musiqa asbobi sotib olish","Toshkentda ishlatilgan musiqa asbobi sotib oling: pianino, gitara, sintezator, skripkani olishdan oldin nimani tekshirish kerak. Ariza qoldiring."),
 hub_t=("Xaridor va sotuvchilarga maslahatlar","Narx, rasm, tekshiruv va xavfsiz savdo haqida qisqacha.","Asbobni qo'ldan olish va sotish bo'yicha maslahatlar","Ishlatilgan musiqa asbobini qanday baholash, rasmga olish, tekshirish va xavfsiz sotib olish yoki sotish mumkin."),
 faq_home=[("O'zingiz ham sotib olasizmi?","Ha, asbob bizga mos kelsa va narxda kelishsak. Bo'lmasa, saytda e'lonini joylashimiz mumkin."),("Ariza qoldirish qancha turadi?","Bepul. Sotish uchun ham, qidirish uchun ham. Savdo shartlarini oldindan kelishamiz."),("Toshkentdan tashqarida bo'lsam-chi?","Ariza qoldirish mumkin. Shahringizni yozing, ko'rik va yetkazishni birga hal qilamiz."),("Qanday asboblarni taklif qilsa bo'ladi?","Klavishli, torli, zarbli, puflama, milliy cholg'ular va ovoz uskunalari. Ikkilansangiz, «Boshqa»ni tanlang."),("Birinchi asbobimni olyapman. Nimadan boshlay?","Kerakli asbob sahifasidagi tekshiruv ro'yxatini o'qing va iloji bo'lsa, ko'rikka chala oladigan odamni olib boring.")],
 ab=("MusiqaBozor loyihasi haqida",["MusiqaBozor asboblarni endi chalmaydigan odamlardan boshlamoqchi bo'lganlarga o'tkazishga yordam beradi. Toshkentda ishlatilgan asboblarni sotib olamiz, egalarining e'lonlarini joylaymiz va qidiruv arizalarini qabul qilamiz.","Loyihani «Sahna» emas, aynan «Сцена» (Scena) musiqa maktabi yaratgan."],"Aloqa","Telefon","Telegram","Arizalarni har kuni soat 8:00 dan 22:00 gacha qabul qilamiz.","Loyiha haqida va aloqa","MusiqaBozor — Toshkentdagi Scena musiqa maktabi loyihasi: ishlatilgan musiqa asboblarini sotish va topishga yordam beramiz. Telefon va Telegram."),
 pr=("Ma'lumotlarni qayta ishlash",[("Nimalarni yig'amiz","Arizada o'zingiz ko'rsatgan ism, telefon va asbob haqidagi ma'lumot, shuningdek, ariza yuborilgan sahifa."),("Nima uchun","Siz bilan bog'lanish va asbobni sotish yoki topishga yordam berish uchun."),("Ariza qanday yetib keladi","Ariza FormSubmit xizmati orqali elektron pochtamizga keladi. Raqamingiz saytda e'lon qilinmaydi."),("Ma'lumotni qanday o'chirish mumkin",f"Telegram orqali yozing yoki {PHONE_H} raqamiga qo'ng'iroq qiling, arizangizni o'chiramiz.")],"MusiqaBozor qanday ma'lumot yig'adi, ular nima uchun kerak va ularni qanday o'chirish mumkin."),
 foot="Toshkentda ishlatilgan musiqa asboblari",proj="Loyiha muallifi:",proj2="Scena musiqa maktabi",
 ads=("E'lonlar","Hozir sotuvda bo'lgan asboblar.","Ishlatilgan musiqa asboblari: Toshkent e'lonlari","Toshkentda sotuvdagi ishlatilgan musiqa asboblari."),sum="so'm",nf=("Bunday sahifa yo'q","Manzil o'zgargan bo'lishi mumkin. Bosh sahifadan boshlang.","Bosh sahifa"),crumb="Bosh sahifa",other_lang="Русский",
 msg_s="Assalomu alaykum! Asbob sotmoqchiman",msg_b="Assalomu alaykum! Ishlatilgan asbob izlayapman",les="Asbob bor-u, hali chalishni bilmaysizmi? Scena maktabida birinchi dars bepul."),
}
T["uz"]["ab"][1][1]="Loyihani Scena musiqa maktabi yaratgan. Biz har kuni ikkala tomonni ham ko'ramiz: bir o'quvchi birinchi asbobini izlaydi, boshqasining eskisi bekor turibdi."
P=lambda d:f'<svg viewBox="0 0 48 48" aria-hidden="true">{d}</svg>'
IC={"piano":P('<path d="M7 10h34v28H7zM7 24h34M14 24v14M21 24v14M28 24v14M35 24v14"/><path class="s" d="M12 24h4v8h-4zM19 24h4v8h-4zM33 24h4v8h-4z"/>'),
"guitar":P('<path d="M29 19 41 7M38 5l5 5M29 19c4 4 1 8-2 9s-2 4-4 8-10 7-15 2-2-13 2-15 7-1 8-4 7-4 11 0z"/><circle class="s" cx="20" cy="28" r="3.5"/>'),
"keys":P('<path d="M4 16h40v16H4zM4 23h40M10 23v9M16 23v9M22 23v9M28 23v9M34 23v9M40 23v9M14 32l-4 10M34 32l4 10"/><circle class="s" cx="10" cy="19.5" r="1.6"/><circle class="s" cx="15" cy="19.5" r="1.6"/>'),
"drums":P('<ellipse cx="24" cy="20" rx="15" ry="6"/><path d="M9 20v15c0 3 7 6 15 6s15-3 15-6V20M9 27l8 12M39 27l-8 12M24 26v15"/><path d="M20 18 8 5M28 18 40 5"/><circle class="s" cx="8" cy="5" r="2"/><circle class="s" cx="40" cy="5" r="2"/>'),
"violin":P('<path d="M24 3v17M21 6h6M21 10h6M24 18c-6 0-8 3-7 7 1 3 1 4-1 6-4 5-2 13 8 13s12-8 8-13c-2-2-2-3-1-6 1-4-1-7-7-7z"/><path d="M20 35h8M42 8 34 42"/><path class="s" d="M22.5 18h3v9h-3z"/>'),
"accordion":P('<path d="M5 11h10v26H5zM33 11h10v26H33zM15 14l3 3 3-3 3 3 3-3 3 3 3-3M15 34l3-3 3 3 3-3 3 3 3-3 3 3M21 14v20M27 14v20"/><circle class="s" cx="10" cy="17" r="1.6"/><circle class="s" cx="10" cy="24" r="1.6"/><circle class="s" cx="10" cy="31" r="1.6"/>'),
"national":P('<path d="M27 21 42 6M39 4l5 5M27 21c5 6 0 13-6 18-5 4-10 5-13 2s-2-8 2-13c5-6 12-11 17-7z"/><path d="M12 28l8 8"/><path class="s" d="m17 29 3-3 3 3-3 3z"/>'),
"audio":P('<path d="M12 4h24v40H12z"/><circle cx="24" cy="30" r="8"/><circle class="s" cx="24" cy="30" r="3"/><circle cx="24" cy="13" r="4"/>')}
pages=[]  # (path, alt)
def url(l,k,mode): t=T[l]; d=t["D"].I[k]; return ("/" if l=="ru" else "/uz/")+d["ss" if mode=="s" else "sb"]+"/"
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace("</","<\\/")+'</script>'
def faqld(q): return ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]})
def faq(t,q): return f'<section class="w faq"><h2>{t["faq"]}</h2>'+"".join(f'<details><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a,b in q)+'</section>'
def ol(x): return '<ol class="chk">'+"".join(f"<li>{e(i)}</li>" for i in x)+"</ol>"
def ul(x): return '<ul class="lst">'+"".join(f"<li>{e(i)}</li>" for i in x)+"</ul>"
def cats(l,modes="sb",skip=None,small=False):
    t=T[l]; o='<div class="cats">'
    for k,d in t["D"].I.items():
        if k==skip: continue
        a="".join(f'<a href="{url(l,k,m)}">{t["n_sell"] if m=="s" else t["n_buy"]}<span class="vh">: {e(d["name"])}</span></a>' for m in modes)
        o+=f'<div class="cat">{IC[k]}<h3>{e(d["name"])}</h3><p class="lk">{a}</p></div>'
    return o+"</div>"
def form(l,mode="s",k=None):
    t=T[l]; ops="".join(f'<option value="{e(d["name"])}"{" selected" if kk==k else ""}>{e(d["name"])}</option>' for kk,d in t["D"].I.items())+f'<option>{t["f_other"]}</option>'
    c=lambda m:" checked" if m==mode else ""
    return f'''<section class="w" id="zayavka"><form class="frm" data-lang="{l}" novalidate><fieldset class="sw"><legend>{t["f_mode"]}</legend><label><input type="radio" name="mode" value="s"{c("s")}><span>{t["f_h_s"]}</span></label><label><input type="radio" name="mode" value="b"{c("b")}><span>{t["f_h_b"]}</span></label></fieldset>
<div class="grid"><label>{t["f_i"]}<select name="instr">{ops}</select></label><label><span class="js-s">{t["f_m"]}</span><span class="js-b">{t["f_w"]}</span><input name="what" autocomplete="off" data-s="{e(t["f_mph"])}" data-b="{e(t["f_wph"])}" placeholder="{e(t["f_mph"] if mode=="s" else t["f_wph"])}"></label><label><span class="js-s">{t["f_p"]}</span><span class="js-b">{t["f_bu"]}</span><input name="price" inputmode="numeric" autocomplete="off" data-s="{e(t["f_pph"])}" data-b="{e(t["f_buph"])}" placeholder="{e(t["f_pph"] if mode=="s" else t["f_buph"])}"></label><label>{t["f_n"]}<input name="name" autocomplete="name"></label><label>{t["f_t"]}<input name="phone" type="tel" autocomplete="tel" value="+998 " required></label></div>
<p class="err" role="alert" hidden>{t["f_err"]}</p><button class="btn" type="submit"><span class="js-s">{t["f_go_s"]}</span><span class="js-b">{t["f_go_b"]}</span></button><p class="mini">{t["f_priv"]} <a href="{t["priv"]}">{t["f_privl"]}</a>.</p>
<div class="res ok" role="status" hidden><h2>{t["f_ok"]}</h2><p><span class="js-s">{t["f_ok_s"]}</span><span class="js-b">{t["f_ok_b"]}</span></p><a class="btn" data-tg href="{TG}">{t["f_tg"]}</a></div><div class="res bad" role="alert" hidden><p>{t["f_fail"]}</p><a class="btn" data-tg href="{TG}">{t["f_tg"]}</a></div></form></section>'''
def page(l,path,alt,title,desc,body,crumbs=(),schema=(),index=True,lastbar=True,ptype="website"):
    t=T[l]; ol_="uz" if l=="ru" else "ru"; full=BASE+path
    ttl=title+(" | MusiqaBozor" if len(title)<=46 else "")
    hl="" if not alt else "".join(f'<link rel="alternate" hreflang="{a}" href="{BASE}{p}">' for a,p in ((l,path),(ol_,alt),("x-default",path if l=="ru" else alt)))
    sc=list(schema); cr=""
    if crumbs:
        cs=[(t["crumb"],t["h"])]+list(crumbs)
        sc.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(cs)]})
        cr='<nav class="w cr" aria-label="breadcrumbs">'+" / ".join(f'<a href="{u}">{e(n)}</a>' if i<len(cs)-1 else f"<span>{e(n)}</span>" for i,(n,u) in enumerate(cs))+"</nav>"
    nav=[(t["n_sell"],t["sell"]),(t["n_buy"],t["buy"])]+([(t["n_ads"],t["adsu"])] if LIST else [])+[(t["n_tips"],t["tips"]),(t["n_about"],t["about"])]
    nv="".join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{n}</a>' for n,u in nav)
    h=f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(ttl)}</title><meta name="description" content="{e(desc)}">{"" if index else '<meta name="robots" content="noindex,follow">'}{f'<link rel="canonical" href="{full}">' if index else ""}{hl}<meta property="og:type" content="{ptype}"><meta property="og:site_name" content="MusiqaBozor"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{full}"><meta property="og:image" content="{BASE}/og-{l}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{"ru_RU" if l=="ru" else "uz_UZ"}"><meta name="twitter:card" content="summary_large_image">{"".join(VERIFY)}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#1B3FAB"><link rel="preload" href="/fonts/unbounded-{"cyrillic" if l=="ru" else "latin"}.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css">{"".join(ld(x) for x in sc)}</head><body>
<header><div class="w hd"><a class="logo" href="{t["h"]}">Musiqa<b>Bozor</b></a><nav class="nav">{nv}</nav><a class="lang" href="{alt or T[ol_]["h"]}" hreflang="{ol_}" lang="{ol_}">{t["other_lang"]}</a></div></header>
<main>{cr}{body}</main>
<footer><div class="w ft"><div><a class="logo" href="{t["h"]}">Musiqa<b>Bozor</b></a><p>{t["foot"]}</p></div><nav>{nv}<a href="{t["priv"]}">{t["pr"][0]}</a></nav><div><p><a href="tel:{PHONE}">{PHONE_H}</a></p><p><a href="{TG}">Telegram @Scene_uz</a></p><p>{t["proj"]} <a href="https://scena.uz{"/uz/" if l=="uz" else "/"}">{t["proj2"]}</a></p></div></div></footer>
{f'<div class="bar"><a href="#zayavka" data-m="s">{t["n_sell"]}</a><a href="#zayavka" data-m="b">{t["n_buy"]}</a><a href="tel:{PHONE}">{t["call"]}</a></div>' if lastbar else ""}<script src="/app.js" defer></script></body></html>'''
    f=OUT+path+("index.html" if path.endswith("/") else ""); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w",encoding="utf-8").write(h)
    if index: pages.append((path,alt,l))
def cap(s): return s[0].upper()+s[1:]
def price(x,t): return f'{x["price"]:,}'.replace(","," ")+" "+t["sum"]
def card(x,l):
    t=T[l]; return f'<a class="ad" href="{t["adsu"]}{x["id"]}/"><img src="/img/{x["photos"][0]}" alt="{e(x["title_"+l])}" loading="lazy" width="400" height="300"><b>{price(x,t)}</b><span>{e(x["title_"+l])}</span></a>'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for l in T:
    t=T[l]; o=T["uz" if l=="ru" else "ru"]; D=t["D"]; ks=list(D.I)
    steps=lambda x:'<ol class="st">'+"".join(f"<li><h4>{a}</h4><p>{b}</p></li>" for a,b in x)+"</ol>"
    guides='<div class="gd">'+"".join(f'<a href="{t["tips"]}{s}/"><h3>{e(h)}</h3><p>{e(d)}</p></a>' for s,h,d,_ in D.G)+"</div>"
    org={"@context":"https://schema.org","@type":"Organization","@id":BASE+"/#org","name":"MusiqaBozor","url":BASE+"/","logo":BASE+"/icon-512.png","telephone":PHONE,"areaServed":"Tashkent, Uzbekistan","sameAs":[TG],"parentOrganization":{"@type":"Organization","name":"Сцена","url":"https://scena.uz/"}}
    ads=f'<section class="w"><h2>{t["ads"][0]}</h2><div class="adg">{"".join(card(x,l) for x in LIST[:8])}</div></section>' if LIST else ""
    page(l,t["h"],o["h"],t["t_home"],t["d_home"],f'''<section class="hero"><div class="w"><h1>{t["h1"]}</h1><p class="ld">{t["lead"]}</p><div class="tags"><a class="tag ts" href="#zayavka" data-m="s"><b>{t["tag_s"]}</b><span>{t["tag_s2"]}</span></a><a class="tag tb" href="#zayavka" data-m="b"><b>{t["tag_b"]}</b><span>{t["tag_b2"]}</span></a></div></div></section>{form(l)}{ads}<section class="w"><h2>{t["cat"]}</h2>{cats(l)}</section><section class="w"><h2>{t["how"]}</h2><div class="two"><div><h3>{t["n_sell"]}</h3>{steps(t["how_s"])}</div><div><h3>{t["n_buy"]}</h3>{steps(t["how_b"])}</div></div></section><section class="w"><h2>{t["read"]}</h2>{guides}</section>{faq(t,t["faq_home"])}''',schema=[org,{"@context":"https://schema.org","@type":"WebSite","name":"MusiqaBozor","url":BASE+"/","inLanguage":["ru","uz"]}])
    for key,hub,m in (("sell","hub_s","s"),("buy","hub_b","b")):
        H=t[hub]; page(l,t[key],o[key],H[2],H[3],f'<section class="w top"><h1>{H[0]}</h1><p class="ld">{H[1]}</p>{cats(l,m)}</section>{form(l,m)}<section class="w"><h2>{t["read"]}</h2>{guides}</section>',[(t["n_sell"] if m=="s" else t["n_buy"],t[key])])
    for k in ks:
        d=D.I[k]
        for m in "sb":
            H=(t["s_t"] if m=="s" else t["b_t"]).format(**d); q=[d["qs"] if m=="s" else d["qb"]]; intro=d["si"] if m=="s" else d["bi"]; hk="sell" if m=="s" else "buy"
            if m=="s":
                main=f'<h2>{t["s_price"]}</h2>{ul(d["f"])}'; side=f'<aside class="note"><h2>{t["s_send"]}</h2>{ul(d["s"])}</aside>'
                desc=f'{H}. {t["s_price"]}: '.rstrip()+" "+d["f"][0]
            else:
                main=f'<h2>{t["b_check"]}</h2>{ol(d["c"])}'; side=f'<aside class="note"><h2>{t["b_tip"]}</h2><p>{e(d["tip"])}</p></aside>'
                desc=f'{H}. {t["b_check"]}: '.rstrip()+" "+d["c"][0]
            if len(desc)>165: desc=desc[:162].rsplit(" ",1)[0].rstrip(",.:;—")+"…"
            om="b" if m=="s" else "s"
            les=f'<p class="les"><a href="https://scena.uz{"/uz/" if l=="uz" else "/"}">{t["les"]}</a></p>' if m=="b" and k not in("audio","national","accordion") else ""
            page(l,url(l,k,m),url("uz" if l=="ru" else "ru",k,m),H,desc,f'<section class="w top ins"><div class="ic">{IC[k]}</div><h1>{e(H)}</h1><p class="ld">{e(intro)}</p><p><a class="btn" href="#zayavka">{t["f_h_s"] if m=="s" else t["f_h_b"]}</a></p></section><section class="w sp"><div>{main}</div>{side}</section>{form(l,m,k)}{faq(t,q)}<section class="w"><p class="alt"><a href="{url(l,k,om)}">{t["also_s"] if m=="s" else t["also_b"]}</a></p>{les}<h2>{t["other"]}</h2>{cats(l,m,k)}</section>',[(t["n_sell"] if m=="s" else t["n_buy"],t[hk]),(d["name"],url(l,k,m))],[{"@context":"https://schema.org","@type":"Service","name":H,"description":intro,"url":BASE+url(l,k,m),"areaServed":{"@type":"City","name":"Tashkent"},"provider":{"@id":BASE+"/#org","@type":"Organization","name":"MusiqaBozor","url":BASE+"/"}}])
    H=t["hub_t"]; page(l,t["tips"],o["tips"],H[2],H[3],f'<section class="w top"><h1>{H[0]}</h1><p class="ld">{H[1]}</p>{guides}</section>{form(l)}',[(t["n_tips"],t["tips"])])
    for i,(s,h,dsc,secs) in enumerate(D.G):
        b="".join(f"<h2>{e(a)}</h2>"+(f"<p>{e(c)}</p>" if isinstance(c,str) else ul(c)) for a,c in secs)
        page(l,f'{t["tips"]}{s}/',f'{o["tips"]}{o["D"].G[i][0]}/',h,dsc,f'<article class="w top art"><h1>{e(h)}</h1><p class="ld">{e(dsc)}</p>{b}</article>{form(l,"s" if i<2 else "b")}<section class="w"><h2>{t["read"]}</h2>{guides}</section>',[(t["n_tips"],t["tips"]),(h,f'{t["tips"]}{s}/')],[{"@context":"https://schema.org","@type":"Article","headline":h,"description":dsc,"inLanguage":l,"datePublished":DATE,"dateModified":DATE,"image":f"{BASE}/og-{l}.png","mainEntityOfPage":f'{BASE}{t["tips"]}{s}/',"author":{"@type":"Organization","name":"MusiqaBozor","url":BASE+"/"},"publisher":{"@type":"Organization","name":"MusiqaBozor","logo":{"@type":"ImageObject","url":BASE+"/icon-512.png"}}}],ptype="article")
    A=t["ab"]; page(l,t["about"],o["about"],A[6],A[7],f'<article class="w top art"><h1>{A[0]}</h1>{"".join(f"<p>{x}</p>" for x in A[1])}<h2>{A[2]}</h2><p>{A[3]}: <a href="tel:{PHONE}">{PHONE_H}</a></p><p>{A[4]}: <a href="{TG}">@Scene_uz</a></p><p>{A[5]}</p></article>{form(l)}',[(t["n_about"],t["about"])])
    R=t["pr"]; page(l,t["priv"],o["priv"],R[0],R[2],f'<article class="w top art"><h1>{R[0]}</h1>{"".join(f"<h2>{a}</h2><p>{b}</p>" for a,b in R[1])}</article>',[(R[0],t["priv"])],lastbar=False)
    if LIST:
        A=t["ads"]
        page(l,t["adsu"],o["adsu"],A[2],A[3],f'<section class="w top"><h1>{A[0]}</h1><p class="ld">{A[1]}</p><div class="adg">{"".join(card(x,l) for x in LIST)}</div></section>{form(l,"b")}',[(A[0],t["adsu"])])
        for x in LIST:
            ti=x["title_"+l]; u=f'{t["adsu"]}{x["id"]}/'; ph="".join(f'<img src="/img/{p}" alt="{e(ti)}" loading="lazy">' for p in x["photos"])
            page(l,u,f'{o["adsu"]}{x["id"]}/',ti,x["desc_"+l][:160],f'<article class="w top art"><h1>{e(ti)}</h1><p class="ld"><b>{price(x,t)}</b></p><div class="adg">{ph}</div><p>{e(x["desc_"+l])}</p></article>{form(l,"b",x.get("cat"))}',[(A[0],t["adsu"]),(ti,u)],[{"@context":"https://schema.org","@type":"Product","name":ti,"description":x["desc_"+l],"image":[f"{BASE}/img/{p}" for p in x["photos"]],"offers":{"@type":"Offer","price":x["price"],"priceCurrency":"UZS","availability":"https://schema.org/InStock","itemCondition":"https://schema.org/UsedCondition","url":BASE+u}}])
N=T["ru"]["nf"]; M=T["uz"]["nf"]
page("ru","/404.html",None,N[0],N[1],f'<section class="w top"><h1>{N[0]}</h1><p class="ld">{N[1]}</p><p><a class="btn" href="/">{N[2]}</a></p><h2 lang="uz">{M[0]}</h2><p lang="uz">{M[1]} <a href="/uz/">{M[2]}</a></p></section>',index=False,lastbar=False)
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for p,a,l in pages:
    r,u=(p,a) if l=="ru" else (a,p); sm+=f'<url><loc>{BASE}{p}</loc><lastmod>{DATE}</lastmod><xhtml:link rel="alternate" hreflang="ru" href="{BASE}{r}"/><xhtml:link rel="alternate" hreflang="uz" href="{BASE}{u}"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{r}"/></url>\n'
W=lambda n,s:open(f"{OUT}/{n}","w",encoding="utf-8").write(s)
W("sitemap.xml",sm+"</urlset>\n"); W("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"); W("CNAME","musiqabozor.uz\n"); W(".nojekyll",""); W(INDEXNOW+".txt",INDEXNOW)
W("app.js",open("app.js",encoding="utf-8").read().replace("__FORM__",FORM).replace("__TG__",TG).replace("__YM__",METRIKA)); shutil.copy("style.css",OUT)
W("favicon.svg",open("favicon.svg").read())
os.makedirs(OUT+"/fonts")
for fam in("unbounded","golos-text"):
    for s in("latin","cyrillic"): shutil.copy(f"fonts/{fam}-{s}.woff2",f"{OUT}/fonts/")
for a in glob.glob("static/*"): shutil.copy(a,OUT)
print(len(pages),"pages")
