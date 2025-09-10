# Importujeme knižnicu random pre výber náhodných znakov
import random
# Definujeme samohlásky a čísla ako reťazce
hlasky = 'aeiouy'
cisla = '0123456789'
# Pomocou list comprehension vytvoríme heslo: striedavo vyberáme písmeno a číslicu
heslo = ''.join(random.choice(hlasky) if i % 2 == 0 else random.choice(cisla) for i in range(9))
# Vypíšeme vygenerované heslo
print('Heslo:', heslo)
# Zapíšeme heslo do súboru
with open('heslo.txt', 'w', encoding='utf-8') as subor:
    subor.write(heslo + '\n')
