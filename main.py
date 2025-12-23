s1 = {2,3,1}
s2 = {'b','a','c'}
s3 = list(zip(s1 , s2))
print(s3,"\n")
List1 = [10,20,30,40,50]
List2 = [100,200,300,400,500]
for x, y in zip(List1, List2[::-1]):
    print(x, y)
stocks = ['reliance' , 'infoysis' , 'tcs']
prices = [2175,1127,2750]
new_dict = {stocks: prices for stocks,
                     prices in zip(stocks , prices)}
print('\n{}'.format(new_dict))