from masks import get_masks_card_number, get_mask_account


def mask_account_card(info):
    num = info.split()[-1]
    if info.startswith("Счет"):
        return f"Счет {get_mask_account(num)}"

    return f"{info[:-len(num)]} {get_masks_card_number(num)}"


card = input("Введите номер и название карты: ")
print(mask_account_card(card))


mask = input("Введите номер карты: ")
print(get_masks_card_number(mask))


marks = input("Введите номер счета: ")
print(get_mask_account(marks))
