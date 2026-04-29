HILAL    = 0b00000
NASSR    = 0b00001
ITTIHAD  = 0b00010
AHLI     = 0b00011
SHABAB   = 0b00100
ITTIFAQ  = 0b00101
TAAWON   = 0b00110
FATEH    = 0b00111
FAIHA    = 0b01000
RAED     = 0b01001
WEHDA    = 0b01010
DAMAC    = 0b01011
RIYADH   = 0b01100
KHALEEJ  = 0b01101
OKHDOOD  = 0b01110
QADISIYA = 0b01111
OROBA    = 0b10000
KHOLOOD  = 0b1000
while True:
    entry = input("\nEnter Hex: ")
    try:
        data = int(entry, 16) & 0xFFFF
        
        t_a_val = data & 0b11111
        t_b_val = (data >> 5) & 0b11111
        stadium_val = (data >> 10) & 0b1
        status_val = (data >> 11) & 0b11
        tourney_val = (data >> 13) & 0b11
        referee_val = (data >> 15) & 0b1

        if t_a_val == HILAL: name_a = "الهلال"
        elif t_a_val == NASSR: name_a = "النصر"
        elif t_a_val == ITTIHAD: name_a = "الاتحاد"
        elif t_a_val == AHLI: name_a = "الأهلي"
        elif t_a_val == SHABAB: name_a = "الشباب"
        elif t_a_val == ITTIFAQ: name_a = "الاتفاق"
        elif t_a_val == TAAWON: name_a = "التعاون"
        elif t_a_val == FATEH: name_a = "الفتح"
        elif t_a_val == FAIHA: name_a = "الفيحاء"
        elif t_a_val == RAED: name_a = "الرائد"
        elif t_a_val == WEHDA: name_a = "الوحدة"
        elif t_a_val == DAMAC: name_a = "ضمك"
        elif t_a_val == RIYADH: name_a = "الرياض"
        elif t_a_val == KHALEEJ: name_a = "الخليج"
        elif t_a_val == OKHDOOD: name_a = "الأخدود"
        elif t_a_val == QADISIYA: name_a = "القادسية"
        elif t_a_val == OROBA: name_a = "العروبة"
        elif t_a_val == KHOLOOD: name_a = "الخلود"
        else: name_a = "غير معروف"

        if t_b_val == HILAL: name_b = "الهلال"
        elif t_b_val == NASSR: name_b = "النصر"
        elif t_b_val == ITTIHAD: name_b = "الاتحاد"
        elif t_b_val == AHLI: name_b = "الأهلي"
        elif t_b_val == SHABAB: name_b = "الشباب"
        elif t_b_val == ITTIFAQ: name_b = "الاتفاق"
        elif t_b_val == TAAWON: name_b = "التعاون"
        elif t_b_val == FATEH: name_b = "الفتح"
        elif t_b_val == FAIHA: name_b = "الفيحاء"
        elif t_b_val == RAED: name_b = "الرائد"
        elif t_b_val == WEHDA: name_b = "الوحدة"
        elif t_b_val == DAMAC: name_b = "ضمك"
        elif t_b_val == RIYADH: name_b = "الرياض"
        elif t_b_val == KHALEEJ: name_b = "الخليج"
        elif t_b_val == OKHDOOD: name_b = "الأخدود"
        elif t_b_val == QADISIYA: name_b = "القادسية"
        elif t_b_val == OROBA: name_b = "العروبة"
        elif t_b_val == KHOLOOD: name_b = "الخلود"
        else: name_b = "غير معروف"

        if status_val == 0: status = "قائمة"
        elif status_val == 1: status = f"فوز {name_a}"
        elif status_val == 2: status = f"فوز {name_b}"
        else: status = "تعادل"

        if tourney_val == 0: tourney = "دوري روشن"
        elif tourney_val == 1: tourney = "كأس الملك"
        elif tourney_val == 2: tourney = "كأس الدرعية"
        else: tourney = "كأس المؤسس"

        stadium = "داخل الوطن" if stadium_val == 0 else "خارج الوطن"
        referee = "محلي" if referee_val == 0 else "أجنبي"
        print("-" * 45)
        print(f" المباراة : {name_a} ضد {name_b} ")
        print(f" البطولة  : {tourney} ")
        print(f" الحالة   : {status} ")
        print(f" الملعب   : {stadium} ")
        print(f" الحكم    : {referee} ")
        print("-" * 45)
        print(f" الباينري : {bin(data)[2:].zfill(16)} ")
        print("-" * 45)
