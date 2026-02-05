cook_book = {}

with open('recipes.txt', encoding='utf-8') as f:
    while True:
        dish_name = f.readline().strip()
        if not dish_name:
            break

        ingredients_count = int(f.readline().strip())
        ingredients = []

        for _ in range(ingredients_count):
            line = f.readline().strip()
            if not line:
                break
            ingredient_name, quantity, measure = line.split(' | ')
            ingredients.append({
                'ingredient_name': ingredient_name.strip(),
                'quantity': int(quantity),
                'measure': measure.strip()
            })

        cook_book[dish_name] = ingredients
        f.readline()

def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish_name in dishes:
        if dish_name not in cook_book:
            print(f"Блюдо '{dish_name}' не найдено в книге рецептов.")
            continue

        for ingredient in cook_book[dish_name]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list

from pprint import pprint

print("\n Список1 ['Запеченный картофель', 'Омлет'], 2 персоны")
shop_list = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)
pprint(shop_list, sort_dicts=False)

print("\n Список2 ['Омлет', 'Фахитос'], 1 персона")
shop_list2 = get_shop_list_by_dishes(['Омлет', 'Фахитос'], 1)
pprint(shop_list2, sort_dicts=False)