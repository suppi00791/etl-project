# Simple ETL Pipeline

def extract():
    # Simulated raw data
    data = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 17},
        {"name": "Charlie", "age": 30}
    ]
    print("Extracted Data:", data)
    return data


def transform(data):
    # Filter only adults (age >= 18)
    transformed = [person for person in data if person["age"] >= 18]
    print("Transformed Data:", transformed)
    return transformed


def load(data):
    # Load = print (can be saving to file/db)
    print("Final Output:")
    for person in data:
        print(person)


if __name__ == "__main__":
    data = extract()
    transformed = transform(data)
    load(transformed)