import requests

BASE_URL = "http://127.0.0.1:5000"

# 1) GET: ดึงข้อมูลทั้งหมด
def get_items():
    resp = requests.get(f"{BASE_URL}/items")
    print("GET /items ->", resp.status_code)
    print(resp.json())

# 2) POST: เพิ่มข้อมูลใหม่
def add_item(name, price, stock):
    new_item = {"name": name, "price": price, "stock": stock}
    resp = requests.post(f"{BASE_URL}/items", json=new_item)
    print("POST /items ->", resp.status_code)
    print(resp.json())

# 3) PUT: แก้ไขข้อมูลตาม index
def update_item(index, name, price, stock):
    updated_item = {"name": name, "price": price, "stock": stock}
    resp = requests.put(f"{BASE_URL}/items/{index}", json=updated_item)
    print("PUT /items/{index} ->", resp.status_code)
    print(resp.json())

# 4) DELETE: ลบข้อมูลตาม index
def delete_item(index):
    resp = requests.delete(f"{BASE_URL}/items/{index}")
    print("DELETE /items/{index} ->", resp.status_code)
    print(resp.json())

if __name__ == "__main__":
    print("\n--- GET items ---")
    get_items()

    print("\n--- ADD item ---")
    add_item("Grapes", 12, 50)

    print("\n--- UPDATE item index 0 ---")
    update_item(0, "Green Apple", 11, 90)

    print("\n--- DELETE item index 1 ---")
    delete_item(1)

    print("\n--- GET items again ---")
    get_items()
