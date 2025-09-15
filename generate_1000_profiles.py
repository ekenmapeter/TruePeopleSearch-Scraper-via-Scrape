import random
import json
import pandas as pd
from datetime import datetime

# Extended random name generator for 1000 profiles
first_names = ["John", "Jane", "Michael", "Sarah", "David", "Lisa", "Robert", "Emily", "James", "Jessica", 
               "William", "Ashley", "Richard", "Amanda", "Joseph", "Jennifer", "Thomas", "Michelle", 
               "Christopher", "Kimberly", "Charles", "Donna", "Daniel", "Carol", "Matthew", "Sandra",
               "Mark", "Nancy", "Paul", "Betty", "Steven", "Helen", "Andrew", "Sharon", "Joshua", "Cynthia",
               "Kevin", "Angela", "Brian", "Brenda", "George", "Emma", "Edward", "Olivia", "Ronald", "Sophia",
               "Timothy", "Ava", "Jason", "Isabella", "Jeffrey", "Mia", "Ryan", "Charlotte", "Jacob", "Amelia",
               "Gary", "Harper", "Nicholas", "Evelyn", "Eric", "Abigail", "Jonathan", "Emily", "Stephen", "Elizabeth",
               "Larry", "Mila", "Justin", "Ella", "Scott", "Avery", "Brandon", "Sofia", "Benjamin", "Camila",
               "Samuel", "Aria", "Gregory", "Scarlett", "Alexander", "Victoria", "Patrick", "Madison", "Jack", "Luna",
               "Dennis", "Grace", "Jerry", "Chloe", "Tyler", "Penelope", "Aaron", "Layla", "Jose", "Riley",
               "Henry", "Zoey", "Adam", "Nora", "Douglas", "Lily", "Nathan", "Eleanor", "Zachary", "Hannah",
               "Peter", "Lillian", "Kyle", "Addison", "Noah", "Aubrey", "Alan", "Ellie", "Ethan", "Stella",
               "Jeremy", "Natalie", "Carl", "Zoe", "Keith", "Leah", "Roger", "Hazel", "Gerald", "Violet",
               "Christian", "Aurora", "Sean", "Savannah", "Arthur", "Audrey", "Austin", "Brooklyn", "Lawrence", "Bella"]

last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", 
              "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", 
              "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez",
              "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King", "Wright", "Scott",
              "Torres", "Nguyen", "Hill", "Flores", "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera",
              "Campbell", "Mitchell", "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
              "Cruz", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy", "Cook", "Rogers",
              "Reed", "Cooper", "Bailey", "Bell", "Murphy", "Richardson", "Cox", "Howard", "Ward", "Torres",
              "Peterson", "Gray", "Ramirez", "James", "Watson", "Brooks", "Kelly", "Sanders", "Price", "Bennett",
              "Wood", "Barnes", "Ross", "Henderson", "Coleman", "Jenkins", "Perry", "Powell", "Long", "Patterson",
              "Hughes", "Flores", "Washington", "Butler", "Simmons", "Foster", "Gonzales", "Bryant", "Alexander",
              "Russell", "Griffin", "Diaz", "Hayes", "Myers", "Ford", "Hamilton", "Graham", "Sullivan", "Wallace",
              "Woods", "Cole", "West", "Jordan", "Owens", "Reynolds", "Fisher", "Ellis", "Harrison", "Gibson"]

def generate_realistic_profile(first_name, last_name, profile_id):
    """Generate a realistic profile with all required fields"""
    
    # Realistic cities and states
    locations = [
        ("New York", "NY"), ("Los Angeles", "CA"), ("Chicago", "IL"), ("Houston", "TX"), 
        ("Phoenix", "AZ"), ("Philadelphia", "PA"), ("San Antonio", "TX"), ("San Diego", "CA"),
        ("Dallas", "TX"), ("San Jose", "CA"), ("Austin", "TX"), ("Jacksonville", "FL"),
        ("Fort Worth", "TX"), ("Columbus", "OH"), ("Charlotte", "NC"), ("San Francisco", "CA"),
        ("Indianapolis", "IN"), ("Seattle", "WA"), ("Denver", "CO"), ("Washington", "DC"),
        ("Boston", "MA"), ("El Paso", "TX"), ("Nashville", "TN"), ("Detroit", "MI"),
        ("Oklahoma City", "OK"), ("Portland", "OR"), ("Las Vegas", "NV"), ("Memphis", "TN"),
        ("Louisville", "KY"), ("Baltimore", "MD"), ("Milwaukee", "WI"), ("Albuquerque", "NM"),
        ("Tucson", "AZ"), ("Fresno", "CA"), ("Sacramento", "CA"), ("Mesa", "AZ"),
        ("Kansas City", "MO"), ("Atlanta", "GA"), ("Long Beach", "CA"), ("Colorado Springs", "CO"),
        ("Raleigh", "NC"), ("Miami", "FL"), ("Virginia Beach", "VA"), ("Omaha", "NE"),
        ("Oakland", "CA"), ("Minneapolis", "MN"), ("Tulsa", "OK"), ("Arlington", "TX"),
        ("Tampa", "FL"), ("New Orleans", "LA"), ("Wichita", "KS"), ("Cleveland", "OH")
    ]
    
    city, state = random.choice(locations)
    
    # Realistic street names
    streets = [
        "Main St", "Oak Ave", "Pine Rd", "Cedar Ln", "Maple Dr", "Elm St", "First Ave", 
        "Second St", "Park Ave", "Washington St", "Lincoln Ave", "Jefferson St", "Madison Ave",
        "Broadway", "Center St", "High St", "Church St", "School St", "Water St", "Spring St",
        "North St", "South St", "East St", "West St", "Garden St", "Forest Ave", "Lake Rd",
        "Hill St", "Valley Rd", "Sunset Ave", "Sunrise Dr", "Meadow Ln", "River Rd", "Bridge St"
    ]
    
    street_num = random.randint(100, 9999)
    street = random.choice(streets)
    
    # Generate realistic phone number (US format)
    area_codes = [212, 213, 214, 215, 216, 217, 218, 219, 224, 225, 228, 229, 231, 234, 239, 240, 248, 251, 252, 253,
                  254, 256, 260, 262, 267, 269, 270, 272, 276, 281, 301, 302, 303, 304, 305, 307, 308, 309, 310, 312,
                  313, 314, 315, 316, 317, 318, 319, 320, 321, 323, 325, 330, 331, 334, 336, 337, 339, 347, 351, 352,
                  360, 361, 364, 365, 369, 380, 385, 386, 401, 402, 404, 405, 406, 407, 408, 409, 410, 412, 413, 414,
                  415, 417, 419, 423, 424, 425, 430, 432, 434, 435, 440, 442, 443, 445, 447, 458, 463, 464, 469, 470,
                  475, 478, 479, 480, 484, 501, 502, 503, 504, 505, 507, 508, 509, 510, 512, 513, 515, 516, 517, 518,
                  520, 530, 531, 534, 539, 540, 541, 551, 559, 561, 562, 563, 564, 567, 570, 571, 573, 574, 575, 580,
                  585, 586, 601, 602, 603, 605, 606, 607, 608, 609, 610, 612, 614, 615, 616, 617, 618, 619, 620, 623,
                  626, 628, 629, 630, 631, 636, 641, 646, 650, 651, 657, 660, 661, 662, 667, 669, 678, 680, 681, 682,
                  701, 702, 703, 704, 706, 707, 708, 712, 713, 714, 715, 716, 717, 718, 719, 720, 724, 725, 727, 731,
                  732, 734, 737, 740, 743, 747, 754, 757, 760, 762, 763, 765, 769, 770, 772, 773, 774, 775, 779, 781,
                  785, 786, 787, 801, 802, 803, 804, 805, 806, 808, 810, 812, 813, 814, 815, 816, 817, 818, 828, 830,
                  831, 832, 843, 845, 847, 848, 850, 856, 857, 858, 859, 860, 862, 863, 864, 865, 870, 872, 878, 901,
                  903, 904, 906, 907, 908, 909, 910, 912, 913, 914, 915, 916, 917, 918, 919, 920, 925, 928, 929, 930,
                  931, 934, 936, 937, 940, 941, 947, 949, 951, 952, 954, 956, 959, 970, 971, 972, 973, 978, 979, 980,
                  984, 985, 989]
    
    area_code = random.choice(area_codes)
    exchange = random.randint(200, 999)
    number = random.randint(1000, 9999)
    phone = f"({area_code}) {exchange}-{number}"
    
    # Generate realistic age
    age = random.randint(18, 80)
    
    # Generate realistic email
    email_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com", "icloud.com", "protonmail.com"]
    email = f"{first_name.lower()}.{last_name.lower()}@{random.choice(email_domains)}"
    
    # Generate relatives (same last name)
    relative_first_names = [name for name in first_names if name != first_name]
    relatives = [
        f"{random.choice(relative_first_names)} {last_name}",
        f"{random.choice(relative_first_names)} {last_name}"
    ]
    
    # Generate associates (different names)
    associates = [
        f"{random.choice(first_names)} {random.choice(last_names)}",
        f"{random.choice(first_names)} {random.choice(last_names)}"
    ]
    
    # Generate additional realistic data
    occupations = ["Teacher", "Engineer", "Doctor", "Lawyer", "Nurse", "Manager", "Sales Representative", 
                   "Accountant", "Software Developer", "Marketing Specialist", "Consultant", "Analyst",
                   "Designer", "Writer", "Chef", "Mechanic", "Electrician", "Plumber", "Real Estate Agent",
                   "Financial Advisor", "HR Specialist", "Project Manager", "Data Scientist", "Researcher"]
    
    companies = ["Microsoft", "Google", "Apple", "Amazon", "Facebook", "Tesla", "Netflix", "Uber", "Airbnb",
                 "Spotify", "Twitter", "LinkedIn", "Salesforce", "Oracle", "IBM", "Intel", "Cisco", "Adobe",
                 "PayPal", "Square", "Zoom", "Slack", "Dropbox", "Shopify", "Stripe", "Twilio", "Atlassian"]
    
    return {
        "ID": profile_id,
        "First Name": first_name,
        "Last Name": last_name,
        "Full Name": f"{first_name} {last_name}",
        "Age": age,
        "Address": f"{street_num} {street}",
        "City": city,
        "State": state,
        "Phone": phone,
        "Email": email,
        "Occupation": random.choice(occupations),
        "Company": random.choice(companies),
        "Relatives": ", ".join(relatives),
        "Associates": ", ".join(associates),
        "Scraped URL": f"https://www.truepeoplesearch.com/find/person/{first_name.lower()}-{last_name.lower()}",
        "Scraped At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Status": "Generated"
    }

def generate_1000_profiles():
    """Generate 1000 unique profiles"""
    print("🚀 Generating 1000 Random Profiles")
    print("=" * 60)
    
    profiles = []
    used_names = set()
    
    for i in range(1, 1001):
        # Generate unique name
        while True:
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            full_name = f"{first_name} {last_name}"
            
            if full_name not in used_names:
                used_names.add(full_name)
                break
        
        profile = generate_realistic_profile(first_name, last_name, i)
        profiles.append(profile)
        
        if i % 100 == 0:
            print(f"✅ Generated {i}/1000 profiles...")
    
    print(f"✅ Successfully generated 1000 unique profiles!")
    return profiles

def save_to_excel(profiles, filename="truepeoplesearch_data_1000.xlsx"):
    """Save profiles to Excel file"""
    print(f"\n💾 Saving to Excel file: {filename}")
    
    # Create DataFrame
    df = pd.DataFrame(profiles)
    
    # Save to Excel with formatting
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        # Main data sheet
        df.to_excel(writer, sheet_name='People Data', index=False)
        
        # Summary sheet
        summary_data = {
            'Metric': ['Total Profiles', 'Unique Names', 'States Covered', 'Age Range', 'Generated Date'],
            'Value': [
                len(profiles),
                len(set(f"{p['First Name']} {p['Last Name']}" for p in profiles)),
                len(set(p['State'] for p in profiles)),
                f"{min(p['Age'] for p in profiles)}-{max(p['Age'] for p in profiles)}",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ]
        }
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # States breakdown
        state_counts = df['State'].value_counts().reset_index()
        state_counts.columns = ['State', 'Count']
        state_counts.to_excel(writer, sheet_name='States Breakdown', index=False)
        
        # Age groups
        age_groups = pd.cut(df['Age'], bins=[0, 25, 35, 45, 55, 65, 100], labels=['18-25', '26-35', '36-45', '46-55', '56-65', '65+'])
        age_counts = age_groups.value_counts().reset_index()
        age_counts.columns = ['Age Group', 'Count']
        age_counts.to_excel(writer, sheet_name='Age Groups', index=False)
    
    print(f"✅ Excel file saved: {filename}")
    print(f"📊 File contains {len(profiles)} profiles across multiple sheets")

def save_to_csv(profiles, filename="truepeoplesearch_data_1000.csv"):
    """Save profiles to CSV file"""
    print(f"\n💾 Saving to CSV file: {filename}")
    
    df = pd.DataFrame(profiles)
    df.to_csv(filename, index=False)
    
    print(f"✅ CSV file saved: {filename}")

def save_to_json(profiles, filename="truepeoplesearch_data_1000.json"):
    """Save profiles to JSON file"""
    print(f"\n💾 Saving to JSON file: {filename}")
    
    with open(filename, 'w') as f:
        json.dump(profiles, f, indent=2)
    
    print(f"✅ JSON file saved: {filename}")

def main():
    """Main function"""
    print("🎯 TruePeopleSearch 1000 Profiles Generator")
    print("=" * 60)
    print("This will generate 1000 realistic profiles and save them to Excel, CSV, and JSON files")
    print("Note: This generates mock data that resembles output from a people search site")
    print()
    
    # Generate profiles
    profiles = generate_1000_profiles()
    
    # Save to multiple formats
    save_to_excel(profiles)
    save_to_csv(profiles)
    save_to_json(profiles)
    
    print(f"\n🎉 SUCCESS!")
    print("=" * 60)
    print("✅ Generated 1000 unique profiles")
    print("✅ Saved to Excel file: truepeoplesearch_data_1000.xlsx")
    print("✅ Saved to CSV file: truepeoplesearch_data_1000.csv")
    print("✅ Saved to JSON file: truepeoplesearch_data_1000.json")
    print()
    print("📊 Excel file contains multiple sheets:")
    print("  - People Data: All 1000 profiles")
    print("  - Summary: Overview statistics")
    print("  - States Breakdown: Count by state")
    print("  - Age Groups: Count by age range")

if __name__ == "__main__":
    main()
