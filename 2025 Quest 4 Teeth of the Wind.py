
# 8/11/25

# Part 1

gears = [1000,981,956,949,930,901,899,880,862,833,815,794,780,764,756,727,708,682,678,651,\
         638,629,616,614,591,589,568,560,549,528,501,473,450,446,444,428,403,375,358,339,\
         326,323,301,283,266,249,230,203,200,179]

multiplier = gears[0] / gears[-1]
rotations = multiplier * 2025
rotations = int(rotations // 1)
print('Part 1 answer:', rotations)

# Part 2

gears = [959,932,928,911,884,877,871,846,842,818,812,787,783,776,775,747,718,704,703,676,\
         661,654,643,620,597,568,539,521,512,490,486,481,458,447,438,436,425,404,380,377,\
         357,342,335,333,324,299,271,267,239,207]

multiplier = gears[0] / gears[-1]
rotations = (10000000000000 / multiplier)
print('Part 2 answer:', rotations, 'rounded up to nearest int')

# Part 2

notes = ('''606
605|605
601|2404
588|588
587|1761
572|572
570|1140
553|553
547|2188
536|536
520|1560
504|504
501|1503
492|492
484|968
473|473
464|464
453|453
449|1347
434|434
433|433
429|429
419|1676
404|404
387|1161
384|384
381|762
364|364
347|1388
339|339
331|662
320|320
306|918
304|304
298|596
294|294
288|864
283|283
276|828
274|274
272|1088
270|270
266|798
250|250
243|243
233|233
217|217
203|203
190|190
146''')

gears = notes.split('\n')
gearsSeperate = []
multiplier = 1
for gear in gears:
    gearPair = gear.split('|')
    gearsSeperate.append(gearPair)

multiplier = 1
for i in range(1, len(gearsSeperate)):
    multiplier = multiplier * int(gearsSeperate[i-1][-1]) / int(gearsSeperate[i][0])

rotations = multiplier * 100
rotations = int(rotations // 1)
print('Part 3 answer:', rotations)


















