# pm09 実行結果まとめ

---

## ex0 — space_station.py (BaseModel & Field)

**実行コマンド**
```
cd 提出用/pm09/ex0
python space_station.py
```

**出力**
```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
Name: International Space Station
Crew: 6 people
Power: 85.5%
Oxygen: 92.3%
Status: Operational
========================================
Expected validation error:
Input should be less than or equal to 20
```

---

## ex1 — alien_contact.py (model_validator)

**実行コマンド**
```
cd 提出用/pm09/ex1
python alien_contact.py
```

**出力**
```
Alien Contact Log Validation
======================================
Valid contact report:
ID: AC_2024_001
Type: radio
Location: Area 51, Nevada
Signal: 8.5/10
Duration: 45 minutes
Witnesses: 5
Message: 'Greetings from Zeta Reticuli'
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```

---

## ex2 — space_crew.py (ネストされたモデル)

**実行コマンド**
```
cd 提出用/pm09/ex2
python space_crew.py
```

**出力**
```
Space Mission Crew Validation
=========================================
Valid mission created:
Mission: Mars Colony Establishment
ID: M2024_MARS
Destination: Mars
Duration: 900 days
Budget: $2500.0M
Crew size: 3
Crew members:
- Sarah Connor (commander) - Mission Command
- John Smith (lieutenant) - Navigation
- Alice Johnson (officer) - Engineering
=========================================
Expected validation error:
Mission must have at least one Commander or Captain
```
