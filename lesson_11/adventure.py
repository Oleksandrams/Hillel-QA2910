adventurers_guild = {
    "guild_name": "Silver Dragon Adventurers Guild",
    "city": "Eldoria, Market District",
    "founded_year": 1287,
    "is_recruiting": False,
    "leadership": {
        "guild_master": "Aldric Stormborn",
        "treasurer": "Mira Goldfinger",
        "contacts": {"raven_post": "tower-3@eldoria.guild", "signal_fire": "North Hill"},
    },
    "branches": {
        "warriors_hall": {
            "leader": "Sir Bran Ironwall",
            "gold_reserve": 12500.40,
            "training_grounds": ["Sword Arena", "Siege Yard", "Shield Wall Court"],
        },
        "mages_tower": {
            "leader": "Archmage Selene Vey",
            "gold_reserve": 30200.00,
            "training_grounds": ["Arcane Library", "Elemental Chamber"],
        },
        "rangers_lodge": {
            "leader": "Fenwick Swiftarrow",
            "gold_reserve": 8750.25,
            "training_grounds": ["Archery Range", "Forest Trail"],
        },
    },
    "adventurers": [
        {
            "id": "A-101",
            "name": "Thorin Oakenhelm",
            "age": 87,
            "race": "Dwarf",
            "branch": "warriors_hall",
            "level": 14,
            "is_veteran": True,
            "inventory": ["Battle Axe", "Iron Shield", "Healing Potion"],
            "quests_completed": {"Goblin Caves": 3, "Bandit Camp": 1},
            "home_address": ("Stonebeard Street 4", "Eldoria", "Mountain Gate"),
        },
        {
            "id": "A-102",
            "name": "Lyra Moonwhisper",
            "age": 213,
            "race": "Elf",
            "branch": "mages_tower",
            "level": 19,
            "is_veteran": True,
            "inventory": ["Staff of Frost", "Spellbook", "Mana Crystal", "Healing Potion"],
            "quests_completed": {"Lich Crypt": 2, "Dragon Lair": 1, "Haunted Mill": 4},
            "home_address": ("Silverleaf Grove 1", "Eldoria", "Elven Quarter"),
        },
        {
            "id": "A-103",
            "name": "Pip Quickfingers",
            "age": 24,
            "race": "Halfling",
            "branch": "rangers_lodge",
            "level": 6,
            "is_veteran": False,
            "inventory": ["Short Bow", "Lockpicks"],
            "quests_completed": {"Lost Sheep": 5},
            "home_address": ("Burrow 12", "Shirevale", " Green Hills "),
        },
        {
            "id": "A-104",
            "name": "Grak the Unlucky",
            "age": 31,
            "race": "Orc",
            "branch": "warriors_hall",
            "level": 3,
            "is_veteran": False,
            "inventory": [],
            "quests_completed": {},
            "home_address": None,
        },
    ],
    "guild_hall_status": {
        "armory": "Stocked (78%)",
        "tavern": "Open",
        "portal": "Closed for Repairs",
    },
}

# ---------------------------------------------------------------------------
# Рівень "Новачок" (доступ по ключах)
# ---------------------------------------------------------------------------
# 1. Вивести ім'я майстра гільдії (guild_master).
print('Task 1:')

print(adventurers_guild['leadership']['guild_master'])
print(adventurers_guild.get('leadership', {})
      .get('guild_master', 'there is no such key'))

# 2. Вивести назву ОСТАННЬОГО тренувального майданчика вежі магів (mages_tower).
print('Task 2:')

print(adventurers_guild['branches']['mages_tower']['training_grounds'][-1])
print(
    adventurers_guild.get('branches', {})
    .get('mages_tower', {})
    .get('training_grounds', [])[-1]
)

# 3. Вивести місто (другий елемент кортежу home_address) третього шукача пригод.
print('Task 3:')

print(adventurers_guild['adventurers'][2]['home_address'][1])
print(
    adventurers_guild.get('adventurers', [])[2]
    .get('home_address', [])[1]
)

# 4. Вивести статус порталу (portal) з guild_hall_status.
print('Task 4:')

print(adventurers_guild['guild_hall_status']['portal'])
print(
    adventurers_guild.get('guild_hall_status', {})
    .get('portal', 'there is no such key')
)

# 5. Безпечно (через .get) спробувати дістати ключ "mascot" з гільдії
#    і вивести "Немає талісмана", якщо його не існує.
print('Task 5:')

print(
    adventurers_guild.get('mascot', 'Немає талісмана')
)


# ---------------------------------------------------------------------------
# Рівень "Мідл" (цикли та фільтрація)
# ---------------------------------------------------------------------------
# 6. Вивести ім'я та рівень (level) кожного шукача пригод.
print('Task 6:')

for adventurer in adventurers_guild['adventurers']:
    print(f'Name: {adventurer['name']}, Level: {adventurer['level']}')

for adventurer in adventurers_guild.get("adventurers", []):
    print(f'Name: {adventurer.get('name')}, Level: {adventurer.get('level')}')

# 7. Порахувати загальний запас золота (gold_reserve) всіх відділень:
print('Task 7:')
#    а) через цикл for з лічильником;
total = 0
for branch in adventurers_guild['branches'].values():
    total += branch['gold_reserve']

print(f'Total gold reserve a: {total}')

#    б) одним рядком через sum().
print(f"Total gold reserve b: {sum(branch['gold_reserve'] for branch in adventurers_guild['branches'].values())}")

# 8. Вивести ID усіх ветеранів (is_veteran: True).
#    Для не-ветеранів вивести: "Шукач A-10X ще не ветеран".
print('Task 8:')

for adventurer in adventurers_guild['adventurers']:
    if adventurer['is_veteran']:
        print(f'Adventurer is veteran -> ID: {adventurer['id']}')
    else:
        print(f'Шукач A-10X ще не ветеран -> ID: {adventurer["id"]}')

# 9. Порахувати, скільки шукачів пригод мають "Healing Potion" в інвентарі.
print('Task 9:')

count_adventurers = 0
for adventurer in adventurers_guild['adventurers']:
    if 'Healing Potion' in adventurer['inventory']:
        count_adventurers += 1

print(f'Adventurers: {count_adventurers}')

# 10. Для кожного відділення вивести його назву та кількість майданчиків.
print('Task 10:')

for branch_name, branch_info in adventurers_guild.get('branches', {}).items():
    print(
        f"branch: {branch_name}, "
        f"training grounds number: {len(branch_info.get('training_grounds', []))}"
    )

# ---------------------------------------------------------------------------
# Рівень "Просунутий" (агрегація, comprehension, None)
# ---------------------------------------------------------------------------
# 11. Для кожного шукача порахувати загальну кількість виконаних квестів
#     (сума значень quests_completed) і вивести "ім'я: N квестів".
print('Task 11:')

for adventurer in adventurers_guild['adventurers']:
    total_quests = sum(adventurer["quests_completed"].values())
    print(f'{adventurer["name"]}: {total_quests} квестів')

# 12. Знайти шукача з найвищим рівнем (підказка: max(..., key=...)).
print('Task 12:')

leader = max(adventurers_guild['adventurers'], key=lambda x: x['level'])
print(f'{leader["name"]}: {leader["level"]}')

# 13. Через dict comprehension створити словник {id: name} для всіх шукачів.
print('Task 13:')

# Базовий синтаксис: {ключ_вираз: значення_вираз for змінна in ітерабельний_об'єкт}

new_dict01 = {
    adventurer['id']: adventurer['name']
    for adventurer in adventurers_guild['adventurers']
}
print(new_dict01)

# 14. Згрупувати імена шукачів за відділенням:
#     {"warriors_hall": [...], "mages_tower": [...], ...}
print('Task 14:')

new_dict02 = {}
for adventurer in adventurers_guild['adventurers']:
    new_dict02.setdefault(adventurer["branch"], []).append(adventurer["name"])
print(new_dict02)

# 15. Вивести квартал (третій елемент home_address) кожного шукача.
#     Врахуй, що адреса може бути None, а в рядку можуть бути зайві пробіли.
print('Task 15:')

new_dict03 = {}
for adventurer in adventurers_guild['adventurers']:
    if adventurer['home_address'] is not None:
        new_dict03[adventurer['name']] = adventurer['home_address'][2].strip()
print(new_dict03)

# 16. Відсортувати шукачів за віком (від молодшого) і вивести "ім'я (вік)".
print('Task 16:')

new_dict04 = {
    adventurer['name']: adventurer['age']
    for adventurer in adventurers_guild['adventurers']
}
sorted_dict = dict(sorted(new_dict04.items(), key=lambda item: item[1]))
print(sorted_dict)

# 17. Знайти відділення з найбільшим запасом золота та ім'я його лідера.
print('Task 17:')

branch_leader = max(adventurers_guild['branches'].values(),
                    key=lambda x: x['gold_reserve'])
print(f'{branch_leader["leader"]}: {branch_leader["gold_reserve"]}')

# 18. Додати новий предмет "Rusty Dagger" в інвентар Grak the Unlucky,
#     знайшовши його за ім'ям (не за індексом!), і вивести його інвентар.
print('Task 18:')

for adventurer in adventurers_guild['adventurers']:
    if adventurer['name'] == 'Grak the Unlucky':
        adventurer['inventory'].append('Rusty Dagger')
        print(f'{adventurer['name']}: {adventurer['inventory']}')
