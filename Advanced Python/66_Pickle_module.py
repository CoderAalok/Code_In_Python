
# Pickle is in python Built-in-Module. It is used to serialize and deserialize python object.
# Serialization is the process of converting a python object into a byte system or binary format.
# Deserialization is the process of converting a byte system or binary format into a python object.

import pickle

user_data = [
    {
        "UserID":"Alpha",
        "Password": "alpha!23"
    },
    {
        "UserID": "Berry",
        "Password": "@berry23"
    }
]


# FILENAME = 'Advanced Python/user_data.pkl'
# # with open(FILENAME, 'wb') as fw:
# #     pickle.dump(user_data, fw)

# with open(FILENAME, 'rb') as fr:
#     data = pickle.load(fr) 
#     print(data)
