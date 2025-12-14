import csv
import numpy as np
import matplotlib.pyplot as plt
import ast
from matplotlib.ticker import MaxNLocator
from networkx.algorithms.bipartite.basic import color
from nltk.app.nemo_app import colors
from statistics import mode

from sympy.abc import alpha

cards = {}
cmcs = []
rarities = []
powers = []
toughnesses = []
colours = []
mana_costs = []
subtypes = []
artists = []

keyword_master_list = []
with open('keywords.txt', mode='r', encoding='utf-8') as file:
    for line in file:
        keyword_master_list.append(line.rstrip())
    file.close()
keywords_count = [0] * len(keyword_master_list)

with open('all_mtg_cards.csv', mode ='r', encoding='utf-8') as file:
    csvFile = csv.reader(file)
    next(csvFile)
    for lines in csvFile:
        if not lines[0] in cards:
            cards[lines[0]] = {}
            if len(lines[6]) > 0:
                cards[lines[0]]['colours'] = ast.literal_eval(lines[6])
                colours.append(lines[6])
            if len(lines[8]) > 0:
                cards[lines[0]]['type'] = lines[8]
            if len(lines[10]) > 0:
                cards[lines[0]]['subtype'] = ast.literal_eval(lines[10])
                subtypes.append(cards[lines[0]]['subtype'])
            if len(lines[5]) > 0:
                cards[lines[0]]['cmc'] = float(lines[5])
                cmcs.append(cards[lines[0]]['cmc'])
            if len(lines[11]) > 0:
                cards[lines[0]]['rarity'] = lines[11]
                rarities.append(cards[lines[0]]['rarity'])
            if len(lines[11]) > 0:
                cards[lines[0]]['power'] = lines[16]
                powers.append(cards[lines[0]]['power'])
            if len(lines[11]) > 0:
                cards[lines[0]]['toughness'] = lines[17]
                toughnesses.append(cards[lines[0]]['toughness'])
            if len(lines[4]) > 0:
                cards[lines[0]]['mana_cost'] = lines[4]
                powers.append(cards[lines[0]]['mana_cost'])
                mana_costs.append(cards[lines[0]]['mana_cost'])
            if len(lines[12]) > 0:
                cards[lines[0]]['text'] = lines[12]
                for keyword in keyword_master_list:
                    if keyword in cards[lines[0]]['text']:
                        keywords_count[keyword_master_list.index(keyword)] += 1
            if len(lines[14]) > 0:
                cards[lines[0]]['artist'] = lines[14]
                artists.append(cards[lines[0]]['artist'])
    file.close()

print(keywords_count)

color_indexer = ['W', 'U', 'B', 'R', 'G']
counts = [0,0,0,0,0]

for i in cards:
    if 'colours' in cards[i].keys():
        for i in cards[i]['colours']:
            if i in color_indexer:
                counts[color_indexer.index(i)] += 1

labels = 'White', 'Blue', 'Black', 'Red', 'Green'

print(counts)

plt.rcParams['font.size'] = 14
colour_colours = ['#ebd79a', 'dodgerblue', '#201b18', '#d22337', '#017c46']
fig, ax = plt.subplots()
#fig.patch.set_facecolor('powderblue')
ax.set_title("Card Colour distribution", fontsize=18, fontweight='bold')
ax.pie(counts, labels=labels, colors=colour_colours,
       wedgeprops={"edgecolor": "black",
                   'linewidth': 0.8,
                   'antialiased': True})
plt.savefig('colour_pie.png', transparent=True)

# There are a handful of types not included as they are from formats not commonly played, such as the plane and scheme cards
types = ['Creature', 'Sorcery', 'Enchantment', 'Instant', 'Artifact', 'Land', 'Planeswalker', 'Battle']
types_count = [0, 0, 0, 0, 0, 0, 0, 0]

for i in cards:
    if 'type' in cards[i].keys():
        weirdFlag = True
        for j in types:
            if j in cards[i]['type']:
                types_count[types.index(j)] += 1
                weirdFlag = False
        if weirdFlag:
            print(cards[i]['type'])

print(types_count)
plt.rcParams['font.size'] = 7
fig, ax = plt.subplots()
ax.set_title("Card type distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
#ax.set_facecolor('powderblue')
ax.bar(types, types_count)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards')
ax.set_xlabel('Card type')
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('type_chart.png', transparent=True)

cmc_vals = list(set(cmcs))
print(cmc_vals)
cmc_counts = [0] * len(cmc_vals)
print(cmc_counts)
print("Max cmc = " + str(max(cmcs)))

for i in cmcs:
    if i in cmc_vals:
        cmc_counts[cmc_vals.index(i)] += 1

print(cmc_vals[:17])

plt.rcParams['font.size'] = 14
fig, ax = plt.subplots()
ax.set_title("Converted mana Cost (CMC) distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
#ax.set_facecolor('powderblue')
ax.bar(cmc_vals[:17], cmc_counts[:17])
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards')
ax.set_xlabel('Converted Mana Cost')
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('cmc_chart.png', transparent=True)

rarity_vals = ['Common', 'Uncommon', 'Rare', 'Mythic']
print(rarity_vals)
rarity_counts = [0] * len(rarity_vals)


for i in rarities:
    if i in rarity_vals:
        rarity_counts[rarity_vals.index(i)] += 1

plt.rcParams['font.size'] = 14
fig, ax = plt.subplots()
ax.set_title("Card rarity distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
#ax.set_facecolor('powderblue')
ax.bar(rarity_vals, rarity_counts)
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards')
ax.set_xlabel('Card rarity')
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('rarity_chart.png', transparent=True)

power_vals = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
print(power_vals)
power_counts = [0] * len(power_vals)

for i in powers:
    try:
        if float(i) in power_vals:
            power_counts[power_vals.index(float(i))] += 1
    except:
        pass
        #print("Weird power, rejected")

print(power_counts)

plt.rcParams['font.size'] = 16
fig, ax = plt.subplots()
ax.set_title("Creature power distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
#ax.set_facecolor('powderblue')
ax.bar(power_vals, power_counts)
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards', fontweight='bold', fontsize=14)
ax.set_xlabel('Power values', fontweight='bold', fontsize=14)
ax.set_ylim(0,5000)
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('power_chart.png', transparent=True)

toughness_vals = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]
print(toughness_vals)
toughness_counts = [0] * len(toughness_vals)

for i in toughnesses:
    try:
        if float(i) in toughness_vals:
            toughness_counts[toughness_vals.index(float(i))] += 1
    except:
        pass
        #print("Weird toughness, rejected")

print(toughness_counts)

plt.rcParams['font.size'] = 16
fig, ax = plt.subplots()
ax.set_title("Creature toughness distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
#ax.set_facecolor('powderblue')
ax.bar(toughness_vals, toughness_counts)
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards')
ax.set_xlabel('Toughness values')
ax.set_ylim(0,5000)
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('toughness_chart.png', transparent=True)

# Colour average thing
average_colour_cost = mode(colours)
print(average_colour_cost)
average_mana_cost = mode(mana_costs)
print(average_mana_cost)
subtypes_sublist = []
for i in subtypes:
    for j in i:
        subtypes_sublist.append(j)

subtype_listset = list(set(subtypes_sublist))
subtype_counts = [0] * len(subtype_listset)
for i in subtypes_sublist:
    if i in subtype_listset:
        subtype_counts[subtype_listset.index(i)] += 1

print(subtype_counts[subtype_listset.index('Human')])

print(power_counts)

paired = sorted(zip(subtype_counts, subtype_listset), reverse=True)
sorted_values, sorted_labels = zip(*paired)
print(sorted_values)
print(sorted_labels)

plt.rcParams['font.size'] = 12
fig, ax = plt.subplots()
ax.set_title("Card subtype distribution", fontsize=18, fontweight='bold')
#fig.patch.set_facecolor('powderblue')
ax.set_facecolor('powderblue')
ax.bar(sorted_labels[:8], sorted_values[:8])
#ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.set_ylabel('No of cards', fontweight='bold', fontsize=14)
ax.set_xlabel('Card subtype', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.grid(axis = 'y')
plt.savefig('subtype_chart.png', transparent=True)

Most_common_subtype = mode(subtypes_sublist)
print(Most_common_subtype)

paired = sorted(zip(keywords_count, keyword_master_list), reverse=True)
sorted_values, sorted_labels = zip(*paired)
print(sorted_values)
print(sorted_labels)

plt.rcParams['font.size'] = 20
plt.rcParams['font.weight'] = 'bold'
plt.rc('ytick', labelsize=25)
fig, ax = plt.subplots(figsize=(13, 6))
ax.set_title("Most common Keyword abilities", fontsize=20, fontweight='bold', x=0.42)
#fig.patch.set_facecolor('powderblue')
ax.barh(sorted_labels[:5], sorted_values[:5])
ax.invert_yaxis()
#ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#ax.set_ylabel('Keyword ability', fontweight='bold', fontsize=18)
ax.set_xlabel('No of cards', fontweight='bold', fontsize=18)
plt.tight_layout()
plt.grid(axis = 'x', color='dimgrey')
plt.savefig('ability_chart.png', transparent=True)

print("Most common artist: " + mode(artists))
print("Total number of unique cards: " + str(len(cards)))
print("Number of Card Types: " + str(len(types)))
print("Number of subtypes: " + str(len(subtype_listset)))
#Equip and enchant were not included in the original list as the card being designed was a creature, and they are not
#   creature keywords
print("Number of keyword abilities: " + str(len(keyword_master_list) + 2))