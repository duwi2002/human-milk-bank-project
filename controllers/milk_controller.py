from models.milk import Milk

milk_batches = []


def add_milk_batch(donor_id, quantity):
    batch_id = len(milk_batches) + 1
    batch = Milk(batch_id, donor_id, quantity)
    milk_batches.append(batch)


def get_all_milk():
    return milk_batches
