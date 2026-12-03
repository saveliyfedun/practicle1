def stepin(x, n):
  if n == 0:
    return 1

  if n < 0:
    return 1 / stepin(x, -n)

  polovina = stepin(x, n // 2)

  if n % 2 == 0:
    return polovina * polovina
  else:
    return x * polovina * polovina


def duzhky(n):
  spysok = []

  def perebir(ryadok, vidkryti, zakryti):
    if len(ryadok) == n * 2:
      spysok.append(ryadok)
      return

    if vidkryti < n:
      perebir(ryadok + "(", vidkryti + 1, zakryti)

    if zakryti < vidkryti:
      perebir(ryadok + ")", vidkryti, zakryti + 1)

  perebir("", 0, 0)
  return spysok


print(stepin(2, 10))
print(duzhky(3))