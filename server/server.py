from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

DATA_FILE = "data.json"

# ฟังก์ชันโหลดข้อมูลจากไฟล์ JSON
def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)  # สร้างไฟล์เปล่าเป็น list
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# ฟังก์ชันบันทึกข้อมูลลงไฟล์ JSON
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    return "Welcome to the JSON API! Use /items to manage your data."


# GET: ดึงข้อมูลทั้งหมด
@app.route('/items', methods=['GET'])
def get_items():
    data = load_data()
    return jsonify(data)

# POST: เพิ่มข้อมูลใหม่
@app.route('/items', methods=['POST'])
def add_item():
    data = load_data()
    new_item = request.get_json()
    data.append(new_item)
    save_data(data)
    return jsonify({"message": "Item added", "item": new_item}), 201

# PUT: แก้ไขข้อมูลตาม index
@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = load_data()
    if 0 <= item_id < len(data):
        data[item_id] = request.get_json()
        save_data(data)
        return jsonify({"message": "Item updated", "item": data[item_id]})
    return jsonify({"error": "Item not found"}), 404

# DELETE: ลบข้อมูลตาม index
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    data = load_data()
    if 0 <= item_id < len(data):
        deleted = data.pop(item_id)
        save_data(data)
        return jsonify({"message": "Item deleted", "item": deleted})
    return jsonify({"error": "Item not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
