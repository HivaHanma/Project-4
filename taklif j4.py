# دریافت ورودی
while True:
    vorodi=input("yek adad ra vared konid (baraye khoroj exit ra type konid): ")
    # exit برای خروج از برنامه
    if vorodi.lower() =="exit":
        print("shoma az barname kharej shodid.")
        break
    # بررسی عدد بودن یا نبودن
    if not vorodi.isdigit():
        print("lotfan yek adad vared konid, na yek kalame. dobare talash konid ")
        continue
    num=int(vorodi)
    # منفی بودن یا نبودن
    if num < 0:
        print("adad vorodi manfi ast, barname motevaghef mishavad. ")
        break
    # پرینت جدول ضرب
    print(f"jadval zarb {num}: ")
    for i in range(1, 11):
        print(f"{num:2} * {i:2} = {num * i:3}")
        print("-"*30)