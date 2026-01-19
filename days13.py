numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
neg_and_zero = [n for n in numbers if n <= 0]
print(neg_and_zero)
# output: [-4, -3, -2, -1, 0]

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [x for sub in list_of_lists for x in sub]
print(flat)
# output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

tuples = [(i, 1, i, i**2, i**3, i**4, i**5) for i in range(0, 11)]
for t in tuples:
    print(t)
# output:
# (0, 1, 0, 0, 0, 0, 0)
# (1, 1, 1, 1, 1, 1, 1)
# (2, 1, 2, 4, 8, 16, 32)
# ...
# (10, 1, 10, 100, 1000, 10000, 100000)

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flat_countries = [[c.upper(), c[:3].upper(), city.upper()] for sub in countries for (c, city) in sub]
print(flat_countries)
# output: [['FINLAND', 'FIN', 'HELSINKI'],
#          ['SWEDEN', 'SWE', 'STOCKHOLM'],
#          ['NORWAY', 'NOR', 'OSLO']]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
dicts = [{'country': c.upper(), 'city': city.upper()} for sub in countries for (c, city) in sub]
print(dicts)
# output: [{'country': 'FINLAND', 'city': 'HELSINKI'},
#          {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
#          {'country': 'NORWAY', 'city': 'OSLO'}]

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
full_names = [f"{first} {last}" for sub in names for (first, last) in sub]
print(full_names)
# output: ['Asabeneh Yetayeh', 'David Smith', 'Donald Trump', 'Bill Gates']

slope = lambda p1, p2: None if p2[0] == p1[0] else (p2[1] - p1[1]) / (p2[0] - p1[0])
intercept = lambda p, m: None if m is None else p[1] - m * p[0]
# convenience: get both (m, b) from two points
line_from_points = lambda p1, p2: (slope(p1, p2), intercept(p1, slope(p1, p2)))

# usage:
p1 = (1, 2)
p2 = (3, 6)
m = slope(p1, p2)            # 2.0
b = intercept(p1, m)         # 0.0
m_b = line_from_points(p1, p2)  # (2.0, 0.0)
print(m, b, m_b)
