# 1-javob:
# a = [1, 2, 3] -->list -> mutable
# a = ["olma", "banan"] --> tupple -> immutable 


# 2-javob:
# [1]
# [1, 2]


# 3-javob:
# args - oddiy malumotlar(1, 2, 3)
# kwargs - nomli malumotlar("jasur", "toyir")


#4-javob:
# a = []
# i = 1
# while i <= 20:
#     if i % 2 == 0:
#         i.append(i*i)
#     i += 1
# print(a)


# 5-javob:
# try — xatolik bolishi mumkin bolgan kodga ishlatiladi
# except — xatolik bolsa ishlaydigan funksiya
# finally — har doim ishlaydigan

# try:
#     a = 10 / 6
# except:
#     print("xato")
# finally:
#     print("tugadi")


# 6-javob:
# savol yoq ekan


# 7-javob:
# return operatri


# 8-javob:
# break - funksiyani toxtatish uchun 
# continue - funksiyani davom ettirish uchun


# 9-javob:
# b) /start kabi slash buyruqlarga javob berishi uchun


# 10-javob:
# Crete Table Students(
#     id: int
#     name: str
#     age: int


# 11-javob:
# SELECT name, age FROM Students WHERE age > 25


# 12-javob:
# DELETE FROM Students WHERE age < 20


# 13-javob:
# UPDATE students SET age = age + 1


# 14-javob:
# SELECT * FROM Students ORDER BY age


# 15-javob:
# SELECT * FROM Students ORDER BY name


# 16-javob:
# DELETE FROM Students WHERE age < 18


# 17-savol:
# SQlite boshqa malumtot bazallridan farqi:
# 1. uni ishlashi uchun server kereakmas


# 18-savol:



# 19-savol:
# json - malumotlarni tartibli korinishda saqlaydigan baza sifatida ishlatiladi


# 20-savol:
# file handling bu pythonda fayllarni ochib uni oqish yozish va uzgartirishga yordam maqsadida ishlatiladi


# 21-savol:
# w - write malumot yozish
# r - read malumot oqish
# a - malumot qoshish


# 22-savol:
# b) connection.commit()


# 23-savol:
# qulay: foydalanuvchisi kam bolsa 
# kamchilik: foydalanuvchisi kop bolsa


# 24-savol:
# INSERT INTO students name, age VALUES ("Ali", 20)


# 25-savol:
# qulay: foydalanuvchisi kam bolsa 
# kamchilik: foydalanuvchisi kop bolsa


# 26-savol:
# pydantic str kelishi kerak bolgan joyda str kelishini tekshiruvchi


# 27-savol:
# class ItemCreate(basemodel):
#     name: str,
#     price : float,
#     in_stock = bool = True

# @app.post("/items")
# def create_item(item: ItemCreate):
#     return item


# 28-savol:


# 29-savol:
# depends avval yozgan kodlarni qayta takrorlamaslikka ishlatiladi


# 30-savol:
# path - users/5
# query - user=5


# 31-savol:
# sqlalchemy


# 32-savol:
# b) @app.delete("/path")


# 33-savol:
# uvicorn main:app --reload


# 34-savol:
# raise HTTPException(status_code = 404, detail="Xatolik")


# 35-savol:
# http - bu server va brauzer ortasida malumot almashsish uchun protokol


# 36-savol:
# status kodlar bu serverga yuborilgan sorovning qisqacha javobi 


# 37-savol:
# request - bu serverga yuborilgan sorov
# method - post, patch shu kabilar
# url = qaysi manzilga sorov borishi
# body = asosiy malumot


# 38-savol:
# get - malumotni olish uchun 
# post - malumot yuklash uchun
# put - malumotni toliq yangilash uchun
# patch -malumotni faqata kerakli qismini yangilash uchun
# delete - malumotni ochirish uchun


#  39-savol:
# get - serverdan malumot olsh uchun ishlatilaydigon metod
# post - serverga malumot joylash uchun ishlatiladigan metod


# 40-savol:
# put - malumotni toliq yangilash uchun
# patch malumotni faqat kerakli qismini yangilash uchun ishlatiladigan metod