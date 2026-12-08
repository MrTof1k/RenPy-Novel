# Глава 2. Наследство с подвохом.

define inheritance_sergey = Character("Сергей", color="#e3bc85")
define inheritance_elena = Character("Елена", color="#f1b9b0")
define inheritance_judge = Character("Судья", color="#c8d8ff")
define inheritance_dubious_lawyer = Character("Юрист из объявления", color="#e3bc85")

define inheritance_starting_balance = 8000000
define inheritance_fraud_fee = 50000
define inheritance_buyout_price = 7500000
define inheritance_unsecured_advance = 1000000

default inheritance_balance = 0
default inheritance_status = ""
default inheritance_documents = []
default inheritance_risks = []
default inheritance_route = ""
default inheritance_registered_share = ""

init 10 python:
    def inheritance_background(filename):
        return Transform(
            "Images/inheritance/" + filename + ".jpg",
            xysize=(config.screen_width, config.screen_height),
            fit="cover"
        )

    def inheritance_rubles(amount):
        return format(amount, ",").replace(",", " ") + " ₽"

    def inheritance_hero_image(pose):
        if player_gender == "female":
            return "inheritance_elin_" + pose

        return "inheritance_artem_" + pose

image inheritance_room = inheritance_background("room")
image inheritance_dubious_office = inheritance_background("dubious_office")
image inheritance_notary_office = inheritance_background("notary_office")
image inheritance_corridor = inheritance_background("corridor")
image inheritance_kitchen = inheritance_background("kitchen")
image inheritance_lawyer_office = inheritance_background("lawyer_office")
image inheritance_court = inheritance_background("court")
image inheritance_mfc = inheritance_background("mfc")
image inheritance_living_room = inheritance_background("living_room")

image inheritance_artem_docs = "Images/inheritance/artem_docs.webp"
image inheritance_artem_phone = "Images/inheritance/artem_phone.webp"
image inheritance_artem_egrn = "Images/inheritance/artem_egrn.webp"
image inheritance_elin_docs = "Images/inheritance/elin_docs.png"
image inheritance_elin_phone = "Images/inheritance/elin_phone.png"
image inheritance_elin_egrn = "Images/inheritance/elin_egrn.png"
image inheritance_dubious = "Images/inheritance/dubious_lawyer.webp"
image inheritance_dubious_pose = "Images/inheritance/dubious_lawyer_pose.webp"
image inheritance_notary = "Images/inheritance/notary.webp"
image inheritance_notary_documents = "Images/inheritance/notary_documents.webp"
image inheritance_sergey = "Images/inheritance/sergey.webp"
image inheritance_sergey_phone = "Images/inheritance/sergey_phone.webp"
image inheritance_elena = "Images/inheritance/elena.webp"
image inheritance_elena_talk = "Images/inheritance/elena_talk.webp"
image inheritance_lawyer = "Images/inheritance/lawyer.webp"
image inheritance_lawyer_talk = "Images/inheritance/lawyer_talk.webp"
image inheritance_judge = "Images/inheritance/judge.webp"
image inheritance_judge_docs = "Images/inheritance/judge_docs.webp"
image inheritance_mfc_clerk = "Images/inheritance/mfc_clerk.webp"

transform inheritance_portrait(horizontal_position):
    xalign horizontal_position
    yalign 1.0
    xysize (int(config.screen_width * 0.34), int(config.screen_height * 0.74))
    fit "contain"

screen inheritance_hud():
    zorder 5
    default inventory_open = False

    frame:
        xpos 18
        ypos 18
        xmaximum int(config.screen_width * 0.57)
        background "#191820e8"
        padding (16, 11)

        vbox:
            spacing 4
            text ("Деньги: " + inheritance_rubles(inheritance_balance)) size int(gui.text_size * 0.78) color "#f1d894"
            text ("Статус: " + inheritance_status) size int(gui.text_size * 0.72) color "#ffffff"
            text ("Риски: " + (", ".join(inheritance_risks) or "нет")) size int(gui.text_size * 0.72) color "#ffcfb7"

            textbutton ("Инвентарь (" + str(len(inheritance_documents)) + ")"):
                action ToggleScreenVariable("inventory_open")
                padding (0, 4)
                text_size int(gui.text_size * 0.72)
                text_color "#a9def4"
                text_hover_color "#ffffff"

            if inventory_open:
                for document in inheritance_documents:
                    text ("• " + document) size int(gui.text_size * 0.67) color "#e9e9f0"

screen inheritance_note(title, paragraphs):
    modal True
    zorder 40

    add Solid("#100e13a8")

    frame:
        align (0.5, 0.53)
        xsize int(config.screen_width * 0.72)
        background "#26232bef"
        padding (26, 20)

        vbox:
            spacing 12

            text title size gui.text_size bold True color "#f1d894"

            for paragraph in paragraphs:
                text paragraph size int(gui.text_size * 0.83) color "#ffffff"

            textbutton "Продолжить":
                action Return()
                xalign 1.0
                text_size int(gui.text_size * 0.88)
                text_color "#a9def4"
                text_hover_color "#ffffff"


label inheritance_start:
    play music [
        "audio/track_1.mp3",
        "audio/track_2.mp3",
        "audio/track_3.mp3",
        "audio/track_4.mp3",
    ] fadein 1.0 loop
    $ inheritance_balance = inheritance_starting_balance
    $ inheritance_status = "Письмо от нотариуса"
    $ inheritance_documents = ["Копия завещания", "Свидетельство о смерти"]
    $ inheritance_risks = ["Неопределённость долей"]
    $ inheritance_route = ""
    $ inheritance_registered_share = ""

    

    scene inheritance_room with fade
    show screen inheritance_hud
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.18) with dissolve

    "На столе лежат письмо нотариуса, копия завещания и свидетельство о смерти тёти Веры. На телефоне — уведомление о необходимости обратиться к нотариусу."
    player "Так. Тётя оставила мне квартиру. Значит, осталось прийти к нотариусу, подписать бумаги и получить ключи? Звучит подозрительно просто."
    player "Главное — не наделать глупостей. К кому обратиться?"

    menu:
        "Пойти к юристу из объявления «Наследство за один день»":
            jump inheritance_fraud_office
        "Обратиться к нотариусу, у которого открыто наследственное дело":
            jump inheritance_first_notary


label inheritance_fraud_office:
    scene inheritance_dubious_office with fade
    show expression inheritance_hero_image("phone") as inheritance_hero at inheritance_portrait(0.12)
    show inheritance_dubious as inheritance_npc at inheritance_portrait(0.87) with dissolve

    "Офис без вывески. На столе — ноутбук, реклама «Наследство без очередей» и терминал для оплаты."
    inheritance_dubious_lawyer "Всё решим. Переведите предоплату 50 000 рублей, а документы можете пока не показывать."
    player "А договор на оказание услуг будет?"
    show inheritance_dubious_pose as inheritance_npc at inheritance_portrait(0.87) with dissolve
    inheritance_dubious_lawyer "Да зачем эти формальности? У нас доверие."

    menu:
        "Перевести деньги и поверить обещаниям":
            player "Хорошо, перевожу."
            inheritance_dubious_lawyer "Отлично. Ожидайте звонка."
            $ inheritance_balance -= inheritance_fraud_fee
            $ inheritance_status = "Доверчивый наследник"
            $ inheritance_risks.append("Предоплата потеряна")
            $ grant_achievement("inheritance_fraud")
            "Через несколько дней номер недоступен. В этой истории вернуть 50 000 ₽ не удаётся."
        "Попросить договор и отказаться от предоплаты без документов":
            inheritance_dubious_lawyer "Вы слишком усложняете. Тогда не будем тратить время."
            $ inheritance_status = "Осторожный наследник"
            player "Сначала проверю, кто оказывает услугу и что мне предлагают подписать."
            "Деньги остались у вас."

    jump inheritance_first_notary


label inheritance_first_notary:
    scene inheritance_notary_office with fade
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.12)
    show inheritance_notary as inheritance_npc at inheritance_portrait(0.87) with dissolve

    notary "Здравствуйте. Завещание действительно, наследственное дело открыто. Сначала нужно установить, кто имеет право на наследство и какое имущество в него входит."
    player "В завещании же написано, что квартира переходит мне."
    notary "Нужно выяснить, какая часть квартиры принадлежала вашей тёте и есть ли наследники с правом на обязательную долю."

    call screen inheritance_note("Срок принятия наследства", (
        "По общему правилу срок принятия наследства составляет шесть месяцев со дня его открытия (ст. 1154 ГК РФ).",
        "Нотариус проверяет состав имущества и круг лиц, имеющих право на наследство."
    ))

    notary "Я направлю запросы. Пока идёт проверка, не обещайте никому продажу квартиры."
    $ inheritance_status = "Наследственное дело открыто"
    $ inheritance_documents.append("Сведения о наследственном деле")
    $ grant_achievement("inheritance_notary")
    "Нотариальные расходы рассчитываются по установленным тарифам. В этой главе они не вычитаются из игрового баланса."

    jump inheritance_shares


label inheritance_shares:
    show inheritance_notary_documents as inheritance_npc at inheritance_portrait(0.87) with dissolve
    "Позже приходит сообщение: «Нам нужно поговорить. Сергей»."

    notary "Квартиру Вера и Сергей приобрели в браке за общие средства. У Веры есть дочь Елена. Ей установлена инвалидность II группы."
    player "Но квартира записана только на тётю. И завещание составлено на меня."
    notary "Запись на имя Веры сама по себе не отменяет совместную собственность супругов. По документам Сергею принадлежит половина квартиры. В наследство входит половина Веры."
    player "А дочь?"
    notary "Елена имеет право на обязательную долю как нетрудоспособный ребёнок наследодателя."

    call screen inheritance_note("Расчёт долей в этой истории", (
        "Квартира условно стоит 12 000 000 ₽. Сергею принадлежит собственная половина, в наследство входит половина Веры (ст. 34 СК РФ и ст. 1150 ГК РФ).",
        "Без завещания Сергей и Елена унаследовали бы поровну: по 1/4 всей квартиры (ст. 1142 ГК РФ).",
        "Обязательная доля Елены составляет 1/8 всей квартиры: половину её доли по закону (ст. 1149 ГК РФ).",
        "Итог: Сергей — 1/2, Елена — 1/8, [player_name] — 3/8. Расчёт учитывает только обстоятельства этого дела."
    ))

    $ inheritance_documents += ["Документы о родстве", "Расчёт долей"]
    $ inheritance_risks.remove("Неопределённость долей")
    player "Подождите. Мне достанутся три восьмых квартиры?"
    notary "Да, по тем документам, которые мы проверили."

    menu:
        "Рассмотреть отказ от наследства":
            jump inheritance_refusal
        "Принять наследство и обсудить доли с другими собственниками":
            jump inheritance_accept


label inheritance_refusal:
    player "Пожалуй, я не хочу связываться с долями, переговорами и возможными долгами."
    notary "Подумайте, прежде чем подписывать заявление. Отказ от наследства впоследствии нельзя изменить или взять обратно (ст. 1157 ГК РФ)."

    menu:
        "Подтвердить отказ":
            player "Подтверждаю."
            $ inheritance_status = "Свободен от наследственного спора"
            $ grant_achievement("inheritance_refusal")
            scene inheritance_living_room with fade
            "Вы отказались от наследства. Долю в квартире вы не получаете."
            "Мирный финал. Цена спокойствия."
            jump inheritance_end
        "Передумать и принять наследство":
            jump inheritance_accept


label inheritance_accept:
    player "Я принимаю наследство. Хочу понять, что ещё может повлиять на квартиру."
    "Вы подаёте заявление о принятии наследства в установленный срок."
    $ inheritance_status = "Наследник"

    notary "У Веры остался кредит. Наследники, принявшие наследство, отвечают по долгам солидарно. Для каждого ответственность ограничена стоимостью того, что он унаследовал."
    $ inheritance_risks.append("Кредит наследодателя")
    call screen inheritance_note("Долги наследодателя", (
        "По ст. 1175 ГК РФ ответственность каждого принявшего наследство наследника ограничена стоимостью перешедшего к нему наследственного имущества.",
        "Точный остаток кредита в этой истории не указан. Он не списывается с игрового баланса."
    ))

    player "Значит, долг остался. С меня могут потребовать сумму в пределах стоимости полученного наследства?"
    notary "Совершенно верно."

    jump inheritance_will


label inheritance_will:
    scene inheritance_corridor with fade
    show expression inheritance_hero_image("phone") as inheritance_hero at inheritance_portrait(0.12)
    show inheritance_sergey_phone as inheritance_npc at inheritance_portrait(0.87) with dissolve

    "В коридоре нотариальной конторы вы созваниваетесь с Сергеем."
    inheritance_sergey "Вера в последние месяцы сильно болела. Она принимала лекарства. Я думаю, завещание можно оспорить."
    player "А болезнь сама по себе может сделать завещание недействительным?"
    show inheritance_notary as inheritance_npc at inheritance_portrait(0.87) with dissolve
    notary "В споре важно доказать, что именно в момент составления завещания человек не мог понимать значение своих действий или руководить ими."
    player "А если кто-то просто не согласен с завещанием?"
    notary "Одного несогласия недостаточно. При споре доказательства оценивает суд."

    call screen inheritance_note("Оспаривание завещания", (
        "Ст. 177 ГК РФ касается способности понимать значение своих действий или руководить ими в момент совершения сделки.",
        "К недействительности завещания также применяются правила ст. 1131 ГК РФ."
    ))

    menu:
        "Решить, что завещание недействительно из-за болезни тёти":
            $ inheritance_status = "Риск ошибочной позиции"
            notary "Пока у вас есть только сведения о болезни. Они сами по себе не доказывают состояние Веры в момент подписания."
        "Дождаться документов и, если подадут иск, опираться на доказательства":
            $ inheritance_status = "Взвешенный наследник"
            $ grant_achievement("inheritance_evidence")
            player "Я не буду строить позицию на предположениях. Нужны доказательства."

    jump inheritance_negotiations


label inheritance_negotiations:
    scene inheritance_kitchen with fade
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.06)
    show inheritance_sergey as inheritance_npc at inheritance_portrait(0.50)
    show inheritance_elena as inheritance_second_npc at inheritance_portrait(0.94) with dissolve

    inheritance_sergey "Я хочу сохранить квартиру. Елена тоже не должна остаться ни с чем."
    show inheritance_elena_talk as inheritance_second_npc at inheritance_portrait(0.94) with dissolve
    inheritance_elena "Я не хочу судиться. Но и от своей доли отказываться не собираюсь."
    player "Я тоже не хочу бесконечного спора. Давайте обсудим варианты."

    menu:
        "Предложить оценку, выкуп долей и письменную сделку":
            inheritance_sergey "Это уже предметный разговор. Давайте оценим квартиру и проверим документы."
            inheritance_elena "И зафиксируем условия письменно."
            $ inheritance_status = "Дипломат"
            $ grant_achievement("inheritance_diplomacy")
            jump inheritance_agreement
        "Потребовать освободить квартиру на основании завещания":
            inheritance_sergey "Завещание не отменяет мою супружескую долю и обязательную долю Елены."
            inheritance_elena "Похоже, без юриста и суда не обойдётся."
            $ inheritance_status = "Конфликт собственников"
            $ inheritance_risks.append("Судебный спор")
            jump inheritance_court_dispute
        "Договориться устно и отложить оформление":
            $ inheritance_status = "Юридический риск"
            $ inheritance_risks.append("Устная договорённость")
            "Вы вспоминаете слова нотариуса: устное обещание не оформляет переход права на недвижимость."
            "Вы решаете обсудить условия сделки с юристом."
            jump inheritance_agreement


label inheritance_agreement:
    scene inheritance_lawyer_office with fade
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.12)
    show inheritance_lawyer as inheritance_npc at inheritance_portrait(0.87) with dissolve

    lawyer "Проверим выписку из ЕГРН, документы о браке и покупке квартиры, права на доли и обременения. Затем согласуем цену и порядок расчётов."
    player "Можно просто перевести деньги Сергею, а документы подписать позже?"
    show inheritance_lawyer_talk as inheritance_npc at inheritance_portrait(0.87) with dissolve
    lawyer "Лучше связать выплату с регистрацией перехода права. Можно использовать аккредитив или банковскую ячейку и заранее прописать, какие документы откроют доступ к деньгам."
    "Стороны обсуждают выкуп 5/8 квартиры за 7 500 000 ₽. Окончательные условия пока не подписаны."

    menu:
        "Проверить соглашение и условия аккредитива":
            player "Банк перечислит деньги только после подтверждения регистрации обеих долей. Проверим, чтобы документы совпадали."
            lawyer "Сверим, кто передаёт каждую долю, на каком основании и сколько получит после регистрации."
            $ inheritance_status = "Безопасный расчёт"
            if "Устная договорённость" in inheritance_risks:
                $ inheritance_risks.remove("Устная договорённость")
            $ inheritance_route = "buyout"
            $ grant_achievement("inheritance_safe_payment")
        "Перевести Сергею аванс по устной договорённости":
            $ inheritance_balance -= inheritance_unsecured_advance
            show inheritance_sergey as inheritance_npc at inheritance_portrait(0.87) with dissolve
            inheritance_sergey "Миллион получил. А с регистрацией разберёмся позже."
            lawyer "Теперь спор может возникнуть и о самой сделке, и о возврате аванса. Договор о выкупе долей так и не оформлен."
            if "Устная договорённость" in inheritance_risks:
                $ inheritance_risks.remove("Устная договорённость")
            $ inheritance_status = "Риск потери денег"
            $ inheritance_risks.append("Возврат аванса под вопросом")
            $ inheritance_route = "advance"

    jump inheritance_registration


label inheritance_court_dispute:
    scene inheritance_court with fade
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.06)
    show inheritance_lawyer as inheritance_second_npc at inheritance_portrait(0.49)
    show inheritance_judge as inheritance_npc at inheritance_portrait(0.94) with dissolve

    inheritance_judge "Суду нужно установить состав наследства, режим собственности супругов и основания для оспаривания завещания."
    player "Но в завещании указана вся квартира!"
    inheritance_judge "Супружеская половина принадлежит Сергею. Елена вправе получить обязательную долю из наследства."
    lawyer "Просим определить доли с учётом этих прав."
    show inheritance_judge_docs as inheritance_npc at inheritance_portrait(0.94) with dissolve
    inheritance_judge "Суд исследовал доказательства. Заболевание Веры само по себе не подтверждает, что она не понимала значения своих действий при подписании завещания."

    "Суд определяет доли: Сергей — 1/2 квартиры, Елена — 1/8, [player_name] — 3/8. Решение вступает в законную силу."
    $ inheritance_documents.append("Вступившее в силу решение суда")
    $ inheritance_risks.remove("Судебный спор")
    $ inheritance_status = "Спор разрешён по закону"
    $ inheritance_route = "court"

    jump inheritance_registration


label inheritance_registration:
    scene inheritance_mfc with fade
    show expression inheritance_hero_image("docs") as inheritance_hero at inheritance_portrait(0.12)
    show inheritance_mfc_clerk as inheritance_npc at inheritance_portrait(0.87) with dissolve

    if inheritance_route == "court":
        "В МФЦ вы подаёте документы для регистрации доли на основании вступившего в силу решения суда."
        $ inheritance_registered_share = "3/8"
    else:
        "После оформления наследства нотариус выдаёт свидетельство и направляет документы на регистрацию наследственных прав."
        $ inheritance_documents.append("Свидетельство о праве на наследство")

        if inheritance_route == "buyout":
            "После регистрации наследственных долей стороны оформляют договор выкупа в надлежащей форме. Вы подаёте документы на регистрацию перехода обеих долей."
            $ inheritance_documents.append("Договор выкупа долей")
            $ inheritance_registered_share = "1/1"
        else:
            "В МФЦ вы запрашиваете выписку на свою наследственную долю. Доли Сергея и Елены остались у них."
            $ inheritance_registered_share = "3/8"

    mfc "Когда в ЕГРН появится запись, проверьте правообладателей, размер доли, ограничения и обременения."
    player "Значит, выписка покажет, какое право зарегистрировано?"
    mfc "Да. Проверьте, что запись совпадает с вашими документами."

    call screen inheritance_note("Государственная регистрация", (
        "Правила регистрации установлены Федеральным законом № 218-ФЗ «О государственной регистрации недвижимости».",
        "Выписка из ЕГРН показывает сведения о зарегистрированном праве. Приём документов в МФЦ предшествует самой регистрации."
    ))

    if inheritance_route == "buyout":
        "После внесения записи о переходе обеих долей банк перечисляет Сергею и Елене согласованные 7 500 000 ₽."
        $ inheritance_balance -= inheritance_buyout_price

    $ inheritance_documents.append("Выписка из ЕГРН")

    menu:
        "Проверить собственников, доли и обременения по выписке":
            $ inheritance_status = "Права зарегистрированы"
            $ grant_achievement("inheritance_egrn")
            show expression inheritance_hero_image("egrn") as inheritance_hero at inheritance_portrait(0.12) with dissolve
            player "В выписке указана доля [inheritance_registered_share]. Неожиданных ограничений нет."
        "Убрать выписку и отложить проверку":
            $ inheritance_status = "Нужна проверка документов"
            $ inheritance_risks.append("Обременения не проверены")
            player "Потом разберусь."
            "Незамеченная ошибка в записи или обременение могут потребовать дополнительных расходов."

    jump inheritance_final


label inheritance_final:
    scene inheritance_living_room with fade
    show expression inheritance_hero_image("egrn") as inheritance_hero at inheritance_portrait(0.18) with dissolve
    "Вы стоите у окна в квартире тёти Веры. На столе лежит выписка из ЕГРН."

    if inheritance_route == "buyout":
        "После выкупа долей вы стали единственным собственником квартиры."
    elif inheritance_route == "court":
        "После судебного спора за вами зарегистрированы 3/8 квартиры."
    else:
        "За вами зарегистрированы 3/8 квартиры. Перевод Сергею не дал вам права на его долю. Вопрос с авансом остался открытым."

    "Завещание помогло вам получить наследство. Итог также зависел от прав других наследников, состава имущества, долгов и того, как были оформлены договорённости."

    jump inheritance_end


label inheritance_end:
    $ inheritance_final_balance = inheritance_rubles(inheritance_balance)
    "Остаток игрового бюджета: [inheritance_final_balance]."
    hide screen inheritance_hud
    return
