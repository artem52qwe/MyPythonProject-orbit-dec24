from app import factory, Settings

assert Settings() is Settings()
events = []
item = factory("regular")
item.subscribe(events.append)
assert item.confirm(3) == 900
assert events == [(Settings().shop, 900)]
assert factory("express").confirm(3) == 1000
print("OK")
