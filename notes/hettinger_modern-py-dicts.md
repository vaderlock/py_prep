# notes
dicts are important across the whole language
identity implies equality
key sharing dicts -> share hash + key (very cheap)
dicts are used for looking something up, sets are for determining whether something is there or not
# practice
class UserProperty:
    def __init__(self, v0, v1, v2, v3, v4):
        self.guido = v0
        self.sarah = v1
        self.barry = v2
        self.rachel = v3
        self.tim = v4

    def __repr__(self):
        return 'UserProperty(%r, %r, %r, %r, %r)' \
            %(self.guide, self.sarah, self.barry, self.rachel, self.tim)

    colors = UserProperty('blue', 'orange', 'green', 'yellow', 'red')
    cities = UserProperty('blue', 'orange', 'green', 'yellow', 'red')

    for user in [colors, cities, fruits]:
        print(vars(user))

    print(list(map()sys.getsizeof, map(vars, [colors, cities, fruits])))

----
def fast_match(key, target_key):
    if key is target_key: return True #fast
    if key.hash != target_key.hash: return False #fast
    return key == target_key #slow

