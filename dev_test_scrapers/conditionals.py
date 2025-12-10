dayCo = 11
i, j = 0, 0
while dayCo < 520:
    if dayCo in [15,16,17,18, 134,135,136,137,138,139,140,141,142,143]:
        i = 1       #-update-
    elif dayCo in [12]:
        i = 4       #-so-far-
    elif 151 < dayCo < 161 or 173 < dayCo < 245:
        i = 2       #-latest-
    elif dayCo < 152:
        i = 0       #-what-we-know
    else:
        i = 3       #-at-a-glance-
    if dayCo in [40]:
        j = 2
    elif dayCo in [43,77]:
        j = 3
    elif dayCo in [12]:
        j = 4
    elif dayCo < 21:
        j = 0
    else:
        j =1
    print('Day Count:' + str(dayCo) + ' i = ' + str(i) + ' j = ' + str(j))
    dayCo += 1