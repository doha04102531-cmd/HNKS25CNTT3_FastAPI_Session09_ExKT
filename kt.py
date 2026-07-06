from fastapi import FastAPI
from pydantic import BaseModel,Field
from datetime import datetime
app = FastAPI()

tickets_db = [
    {
    "id": 1, 
     "movie_name": "Doctor Strange 3", 
     "room_code": "IMAX-01", 
     "quantity": 2, 
     "status": "confirmed", 
     "created_at": "2026-07-01T19:00:00Z"
     },
    {
        "id": 2, 
        "movie_name": "Avatar 3", 
        "room_code": "PREMIUM-02", 
        "quantity": 1, 
        "status": "confirmed", 
        "created_at": "2026-07-01T20:15:00Z"
        }
]

class FormCreateTicket(BaseModel):
    movie_name: str = Field(..., min_length=1)  
    room_code: str = Field(..., min_length=1)  
    quantity: int = Field(..., ge=1, le=10)

@app.get("/tickets")
def get_tickets():
    return {
        "statusCode": 200,
        "message": "Lấy danh sách vé thành công!",
        "data": tickets_db,
        "error": None,
        "timestamp": datetime.now(),
        "path": "/tickets"
    }

@app.post("/tickets")
def create_ticket(item:FormCreateTicket):
    for t in tickets_db:
        if t['movie_name'] == item.movie_name and t['room_code'] == item.room_code :
            return {
                "statusCode": 400,
                "message": "Lỗi: Vé xem phim tại phòng chiếu này đã được đặt!",
                "data": None,
                "error": "ERR-CINE-01: Ticket conflict for movie and room combination.",
                "timestamp": datetime.now(),
                "path": "/tickets"
            }
        

    
    new_ticket = {
        # "id":
        "movie_name": item.movie_name,
        "room_code": item.room_code,
        "quantity": item.quantity,
        "status": "confirmed",
        "created_at": datetime.now(),
    }

    tickets_db.append(new_ticket)

    return {
        "statusCode": 201,
        "message": "Đặt vé thành công!",
        "data": new_ticket,
        "error": None,
        "timestamp": datetime.now(),
        "path": "/tickets"
    }


@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int):
    for t in tickets_db:
        if t["id"] == ticket_id:
            tickets_db.remove(t)
            return {
                "statusCode": 200,
                "message": "Hủy vé thành công!",
                "data": None,
                "error": None,
                "timestamp": datetime.now(),
                "path": "/tickets"
            }
    return {
        "statusCode": 404,
                "message": "Lỗi: Không tìm thấy mã vé yêu cầu!",
                "data": None,
                "error": None,
                "timestamp": datetime.now(),
                "path": "/tickets"
    }