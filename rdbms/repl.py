from rdbms.storage import *

print("Starting storage test...")

create_table("users", {"id":"INT","name":"TEXT"}, "id", ["name"])
insert_row("users", {"id":1,"name":"Alice"})
insert_row("users", {"id":2,"name":"Bob"})

print(select_all("users"))
print(select_where("users","id",1))

update_where("users","id",1,{"name":"Alicia"})
print(select_all("users"))

delete_where("users","id",2)
print(select_all("users"))
