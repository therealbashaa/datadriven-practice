def running_total(deposits):
  for i in range(len(deposits)):
    if i == len(deposits)-1:
      break
    else:
      deposits[i+1] = deposits[i]+deposits[i+1]    
  return deposits
