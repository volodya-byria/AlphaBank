def get_masks_card_number(mask):
    card = mask.replace(" ", "")
    return f"{card[:4]} {card[4:6]}** **** {card[-4:]}"


def get_mask_account(masks):
    return f"**{masks[-4:]}"