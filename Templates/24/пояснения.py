# максимум
# n букв A
for i in range(0, len(fr) - n):
  s = fr[i: i + n + 1]

# минимум
# n букв A
for i in range(1, len(fr) - n + 1):
  s = fr[i: i + n - 1]