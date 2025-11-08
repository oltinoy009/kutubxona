kutubxona =[]
while True:
    print("""===Kutubxona tizimi===
          1.kitob qoshish 
          2.kitoblar royxatini  korish
          3.kitobni qidirish
          4.kitobni ochirish
          5.chiqish""")
    tanlov=input("Tanlang")
    if tanlov =="1":
        nom=input("kitob nomi: ")
        muallif=input("muallif: ")
        yil=input("Yili :")
        kutubxona.append({"nom": nom,"muallif":muallif,"yil":yil})
        print("kitob qoshildi ")
        
    elif tanlov =="2":
        if kutubxona:
            print("kutubxonadagi kitoblar: ")
            for i,k in enumerate(kutubxona,1):
                print(f"{i}.{k['nom']}({k['muallif']}),{['yil']}")
        else:
            print("kutubxona bosh")
    elif tanlov =="3":
        qidiruv =input("qaysi kitobni qidiryabsz")
        topildi=False
        for k in kutubxona:
            if qidiruv.lower() in k["nom"].lower():
                print(f"topildi:{k['nom']}({k['muallif']}),{k['yil']}")
                topildi =True 
            if not topildi:
                print('kitob topilmadi')
                    
    elif tanlov== "4":
        nom = input("ochiriladigan kitob nomi: ")
        for k in kutubxona:
            if nom.lower() == k['nom'].lower():
                kutubxona .remove(k)
                print("kitob ochirildi.")
                break
        else:
            print("bunday kitob topilmadi")
    elif tanlov =="5":
        print("dastur tugatildi")
        break
    else:
        print("notogri tanlov! ")