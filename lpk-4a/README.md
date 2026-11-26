# LKP 4A — RESTful API Sederhana dengan Express.js

API CRUD sederhana berbasis Express.js menggunakan penyimpanan array *in-memory*.

## Cara Menjalankan

```bash
cd lpk-4a
npm install
npm run dev   # atau: npm start
```

Server berjalan di `http://localhost:3000`.

## Dokumentasi Endpoint

### 1. Ambil Semua Item
- **Method**: `GET`
- **URL**: `/api/items`
- **Response (`200 OK`)**:
```json
{
  "sukses": true,
  "data": [
    { "id": 1, "nama": "Laptop", "harga": 8000000 },
    { "id": 2, "nama": "Mouse", "harga": 150000 }
  ]
}
```

### 2. Ambil Item Berdasarkan ID
- **Method**: `GET`
- **URL**: `/api/items/:id`
- **Response (`200 OK`)**:
```json
{
  "sukses": true,
  "data": { "id": 1, "nama": "Laptop", "harga": 8000000 }
}
```
- **Response (`404 Not Found`)**:
```json
{
  "sukses": false,
  "pesan": "Item tidak ditemukan"
}
```

### 3. Tambah Item Baru
- **Method**: `POST`
- **URL**: `/api/items`
- **Headers**: `Content-Type: application/json`
- **Body**:
```json
{
  "nama": "Keyboard",
  "harga": 300000
}
```
- **Response (`201 Created`)**:
```json
{
  "sukses": true,
  "data": { "id": 3, "nama": "Keyboard", "harga": 300000 }
}
```
- **Response (`400 Bad Request`)** (jika `nama` atau `harga` kosong):
```json
{
  "sukses": false,
  "pesan": "nama dan harga wajib diisi"
}
```

### 4. Update Item
- **Method**: `PUT`
- **URL**: `/api/items/:id`
- **Headers**: `Content-Type: application/json`
- **Body**:
```json
{
  "harga": 7500000
}
```
- **Response (`200 OK`)**:
```json
{
  "sukses": true,
  "data": { "id": 1, "nama": "Laptop", "harga": 7500000 }
}
```
- **Response (`404 Not Found`)**: jika ID tidak ditemukan.

### 5. Hapus Item
- **Method**: `DELETE`
- **URL**: `/api/items/:id`
- **Response (`200 OK`)**:
```json
{
  "sukses": true,
  "pesan": "Item berhasil dihapus"
}
```
- **Response (`404 Not Found`)**: jika ID tidak ditemukan.
