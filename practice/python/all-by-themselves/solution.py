def square_list(values: list) -> list:
  for i in range(len(values)):
    values[i] = values[i]*values[i]
    if i == len(values):
      break
  return values
