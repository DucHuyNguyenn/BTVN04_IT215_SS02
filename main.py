from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/books/low-stock")
def get_book_low_stock():
    data = []
    if len(books) == 0:
        return {"message":"Không có sách nào sắp hết hàng", "data":data}
    for book in books:
        if book["quantity"] <= 5 and book["quantity"] >=0:
            data.append(book)
    return {"message":"Danh sách sách sắp hết hàng","data":data}
#input của bài toán này là một danh sách books với số lượng của nó
# output mong muốn là một danh sách có số lượng sách bé= 5 và không âm và phải có key quantity và có một message
# điều kiện là bé hơn 5
# phần 2 là 
# ta có 2 cách một là xài vong for để lập 2 là xài list comprehension
# so sánh trên tiêu chí Độ dễ hiểu : for,Độ ngắn gọn:List comprehension,Dễ xử lý bẫy dữ liệu:List comprehension,Dễ bảo trì:List comprehension





