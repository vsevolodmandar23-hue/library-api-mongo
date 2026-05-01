import pytest


@pytest.mark.asyncio
async def test_create_book(client):
    response = await client.post("/books", json={
        "title": "Dune",
        "author": "Frank Herbert",
        "description": "Sci-fi novel",
        "status": "available",
        "year": 1965,
    })

    assert response.status_code == 201
    data = response.json()
    assert data["_id"] == "book-1"
    assert data["title"] == "Dune"


@pytest.mark.asyncio
async def test_validation_error(client):
    response = await client.post("/books", json={
        "title": "",
        "author": "Frank Herbert",
        "year": -1,
    })

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_books_with_limit_offset(client):
    for title in ["A", "B", "C"]:
        await client.post("/books", json={
            "title": title,
            "author": "Author",
            "status": "available",
            "year": 2000,
        })

    response = await client.get("/books?limit=2&offset=1")

    assert response.status_code == 200
    data = response.json()
    assert data["limit"] == 2
    assert data["offset"] == 1
    assert data["total"] == 3
    assert len(data["items"]) == 2


@pytest.mark.asyncio
async def test_get_book_by_id(client):
    created = await client.post("/books", json={
        "title": "1984",
        "author": "George Orwell",
        "status": "borrowed",
        "year": 1949,
    })
    book_id = created.json()["_id"]

    response = await client.get(f"/books/{book_id}")

    assert response.status_code == 200
    assert response.json()["_id"] == book_id


@pytest.mark.asyncio
async def test_get_book_not_found(client):
    response = await client.get("/books/missing")

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_filter_by_status_and_author(client):
    await client.post("/books", json={"title": "Dune", "author": "Frank Herbert", "status": "available", "year": 1965})
    await client.post("/books", json={"title": "Animal Farm", "author": "George Orwell", "status": "borrowed", "year": 1945})

    response = await client.get("/books?status=available&author=frank")

    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["title"] == "Dune"


@pytest.mark.asyncio
async def test_sort_by_year_desc(client):
    await client.post("/books", json={"title": "Old", "author": "A", "status": "available", "year": 1900})
    await client.post("/books", json={"title": "New", "author": "A", "status": "available", "year": 2020})

    response = await client.get("/books?sort_by=year&sort_order=desc")

    assert response.status_code == 200
    items = response.json()["items"]
    assert items[0]["title"] == "New"


@pytest.mark.asyncio
async def test_delete_is_idempotent(client):
    created = await client.post("/books", json={"title": "Book", "author": "A", "status": "available", "year": 2000})
    book_id = created.json()["_id"]

    first = await client.delete(f"/books/{book_id}")
    second = await client.delete(f"/books/{book_id}")

    assert first.status_code == 204
    assert second.status_code == 204
