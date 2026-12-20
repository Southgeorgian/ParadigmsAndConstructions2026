def field(items, *args):
    """Выдаёт значения одного поля или словари с выбранными полями."""
    assert len(args) > 0, "Укажите хотя бы одно поле"

    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            row = {key: item[key] for key in args
                   if item.get(key) is not None}
            if row:
                yield row


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "color": "black"},
        {"title": None, "price": None}
    ]

    print(list(field(goods, "title")))
    for product in field(goods, "title", "price"):
        print(product)

    prices = [{"price": 0}, {"price": None}, {}, {"price": 500}]
    print(list(field(prices, "price")))
