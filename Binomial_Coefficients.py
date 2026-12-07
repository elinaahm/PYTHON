B=[[0 for k in range(10)]for n in range(10)]
for n in range(10):
    for k in range(n+1):
      if k==0 or k==n:
         B[n][k]=1
      else:
         B[n][k]=B[n-1][k-1]+B[n-1][k]

for n in range(10):
    for k in range(n + 1):
        print(B[n][k], end=" ")
    print()

            