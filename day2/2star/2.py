
pre = list('roggyrgyoyvyyrvyrgovrrvrgorgvrrygroyyorvgryggvrygoryoyygovrorvrvgrorgygyrvryoroorryryrgrrorvrrgrgrrvrrvgvggryoyoyvyrvrrroyrrgvorvyrrvgyggroggrrrrgyrgvgvvgvrrvrgryoogrvrrryvvgyrryorrvygrrrrrrryrorrgvoyoyyygvrrrgoyyrrrgygvoogyrvrrrygrgrooovogrryrggrvvrygygvrgrggggryrrrorygvyyrrgrrrgvyyoryvorvrgryrrrryyvrorrggryyyvrrrgovyvoogvgyorroyrvyyyvgyygorryoygrogrrrvgrvgvygovyygrvrrrrvgyyvgooryrrrryyroyorrrooogyyrrgogyvgygvoogrrvoygvvyrgvoororrvgroooovgoogrroggvvroryyyoyoyvyvvyrrvyggvoygyygoygvryyyvgyvrrgyggrryovryvyrrrrrorvrgrggvgyygogyrovrvogrvorgryrrvvgvgrvygrgyrrrvroyvovoggrgvrvrrgryrryrrggggrgvrgvyyogoygrrrygoryrvyrrryorrrrovgvrrryrorvgyygrvvggyvvygyvyyyggrvryyoorrrgvryrrvgrgvgyoryoryrogvrvyorgoggryoryrryyvrggrygvygooryggogyyggygggrrrrrvyrrgrgorgyvoryrrgrorooogrgvyrgyorvvgyoogrorrryrovogoovoogyggrgvgyygvrrvgrooygrggoovvyvrrgorrgorgryrygrrgvryrvrvrrvvrgvyrrorrorvgroorgryrrrrgvgygrrgoyggooryyrgggyoorovrygrrovgrygyoyo')
input = []
pattern = list('roygbv')
i = 0

while i < len(pattern):
    for x in pre:
        if i == 0:
            z = 0
        else:
            z = len(pattern) - i
        if x == pattern[z]:
            input.append(x)
    i += 1

answer = 0
i = 0
p = 1

while i < len(input):
    if input[i] == pattern[p]:
        i += 1
    if p < len(pattern) - 1:
        p += 1
    else: 
        p = 0
    answer += 1

print(answer)