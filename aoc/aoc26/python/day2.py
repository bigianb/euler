from collections import Counter

input = "oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog"


def dist(start, end):
    str = "roygbvroygbv"
    i0 = str.find(start)
    i1 = str.find(end, i0 + 1)
    #print(f"{start} to {end} is dist {i1-i0}")
    return i1 - i0

def multidist(str):
    total = 0
    for i in range(1, len(str)):
        total += dist(str[i-1], str[i])
    return total

print(multidist('robbvb'))
print(multidist('r' + input))

def optidist(str):
    cur = 'r'
    counts = dict(Counter(str))
    total = 0
    for i in range(0, len(str)):
        max_d = 0
        max_c = None
        for cc in 'roygbv':
            if cc in counts and counts[cc] > 0:
                d = dist(cur, cc)
                if d > max_d:
                    max_d = d
                    max_c = cc
        total += max_d
        counts[max_c] = counts[max_c] - 1
        cur = max_c

    return total

print(optidist('roygbvroygbvroygbv'))
print(optidist(input))
