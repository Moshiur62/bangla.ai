#!/usr/bin/env python3
"""Build taxonomy.json — 50 topics x 5 subtopics for BanglaBot dataset."""

import json
import os

TAXONOMY = {
    "version": "1.0.0",
    "created_at": "2026-12-17T00:00:00Z",
    "description": "BanglaBot Bangladesh-focused Bengali assistant taxonomy: 50 topics x 5 subtopics",
    "topics": {
        "T01": {
            "name_en": "History",
            "name_bn": "ইতিহাস",
            "subtopics": [
                "Ancient Bengal & kingdoms",
                "Medieval Bengal & Sultanate",
                "Mughal & colonial Bengal",
                "Pakistan period (1947-1971)",
                "Post-independence Bangladesh (1971-present)",
            ],
        },
        "T02": {
            "name_en": "Language Movement & Liberation War",
            "name_bn": "ভাষা আন্দোলন ও মুক্তিযুদ্ধ",
            "subtopics": [
                "1952 Language Movement",
                "Six-point movement & 1970 election",
                "Liberation War 1971",
                "Martyrs & martyrs memorials",
                "Victory Day & Independence Day",
            ],
        },
        "T03": {
            "name_en": "Geography",
            "name_bn": "ভূগোল",
            "subtopics": [
                "Administrative divisions & districts",
                "Rivers & river systems",
                "Climate & seasons",
                "Natural resources & minerals",
                "Border & coastline",
            ],
        },
        "T04": {
            "name_en": "Constitution",
            "name_bn": "সংবিধান",
            "subtopics": [
                "Constitution of Bangladesh 1972",
                "Fundamental rights",
                "Amendments",
                "Judiciary structure",
                "Citizenship",
            ],
        },
        "T05": {
            "name_en": "Government & Local Administration",
            "name_bn": "সরকার ও স্থানীয় প্রশাসন",
            "subtopics": [
                "President & Prime Minister",
                "Ministries & divisions",
                "District administration",
                "Union Parishad & local bodies",
                "Civil service",
            ],
        },
        "T06": {
            "name_en": "Citizen Services",
            "name_bn": "নাগরিক সেবা",
            "subtopics": [
                "National ID (NID)",
                "Birth & death registration",
                "Passport",
                "E-TIN & citizen portal",
                "Public service commission",
            ],
        },
        "T07": {
            "name_en": "Law & Legal Aid",
            "name_bn": "আইন ও আইনি সহায়তা",
            "subtopics": [
                "Criminal law & procedure",
                "Family law",
                "Property law",
                "Legal aid & courts",
                "Human rights law",
            ],
        },
        "T08": {
            "name_en": "Elections",
            "name_bn": "নির্বাচন",
            "subtopics": [
                "Election Commission",
                "Voter registration",
                "General elections",
                "Local government elections",
                "Electoral laws & code of conduct",
            ],
        },
        "T09": {
            "name_en": "Economy",
            "name_bn": "অর্থনীতি",
            "subtopics": [
                "GDP & economic growth",
                "Inflation & cost of living",
                "Major industries",
                "Foreign trade & remittance",
                "Budget & fiscal policy",
            ],
        },
        "T10": {
            "name_en": "Banking & Personal Finance",
            "name_bn": "ব্যাংকিং ও ব্যক্তিগত অর্থ ব্যবস্থাপনা",
            "subtopics": [
                "Bank accounts & deposits",
                "Loans & credit",
                "Islamic banking",
                "Central bank (Bangladesh Bank)",
                "Personal savings & investment",
            ],
        },
        "T11": {
            "name_en": "Digital Payments",
            "name_bn": "ডিজিটাল পেমেন্ট",
            "subtopics": [
                "Mobile financial services (bKash, Nagad, Rocket)",
                "Internet banking & cards",
                "QR payments",
                "Digital wallets & fintech",
                "Payment security & fraud",
            ],
        },
        "T12": {
            "name_en": "Tax & Customs",
            "name_bn": "কর ও কাস্টমস",
            "subtopics": [
                "Income tax",
                "VAT",
                "Customs duty",
                "Tax filing & returns",
                "Tax exemptions & incentives",
            ],
        },
        "T13": {
            "name_en": "Entrepreneurship",
            "name_bn": "উদ্যোক্তা",
            "subtopics": [
                "Business registration",
                "Startup ecosystem",
                "Funding & venture capital",
                "Women entrepreneurs",
                "Business regulations",
            ],
        },
        "T14": {
            "name_en": "E-commerce",
            "name_bn": "ই-কমার্স",
            "subtopics": [
                "Online marketplaces",
                "Consumer rights in e-commerce",
                "Digital marketing",
                "Delivery & logistics",
                "E-commerce law",
            ],
        },
        "T15": {
            "name_en": "Agriculture",
            "name_bn": "কৃষি",
            "subtopics": [
                "Crop cultivation",
                "Irrigation",
                "Fertilizer & seeds",
                "Agricultural credit",
                "Farm machinery",
            ],
        },
        "T16": {
            "name_en": "Fisheries",
            "name_bn": "মৎস্য",
            "subtopics": [
                "Fish culture",
                "Capture fisheries",
                "Fish species",
                "Fish processing & export",
                "Fisheries conservation",
            ],
        },
        "T17": {
            "name_en": "Livestock",
            "name_bn": "পশুসম্পদ",
            "subtopics": [
                "Cattle & dairy",
                "Poultry",
                "Goat & sheep",
                "Veterinary services",
                "Animal feed & breed",
            ],
        },
        "T18": {
            "name_en": "Food & Nutrition",
            "name_bn": "খাদ্য ও পুষ্টি",
            "subtopics": [
                "Traditional Bengali food",
                "Balanced diet",
                "Malnutrition",
                "Food safety",
                "School feeding programs",
            ],
        },
        "T19": {
            "name_en": "General Health",
            "name_bn": "স্বাস্থ্য",
            "subtopics": [
                "Common diseases",
                "Preventive care",
                "Hospitals & clinics",
                "Medicines & pharmacies",
                "Health insurance",
            ],
        },
        "T20": {
            "name_en": "Healthcare & Emergency Assistance",
            "name_bn": "স্বাস্থ্যসেবা ও জরুরি সহায়তা",
            "subtopics": [
                "Emergency services (999, ambulance)",
                "First aid",
                "Blood donation",
                "Disaster health response",
                "Health helplines",
            ],
        },
        "T21": {
            "name_en": "Maternal/Child/Adolescent Health",
            "name_bn": "মাতৃ/শিশু/কিশোর স্বাস্থ্য",
            "subtopics": [
                "Maternal care",
                "Child vaccination",
                "Adolescent health",
                "Family planning",
                "Nutrition for mother & child",
            ],
        },
        "T22": {
            "name_en": "Mental Health",
            "name_bn": "মানসিক স্বাস্থ্য",
            "subtopics": [
                "Depression & anxiety",
                "Stress management",
                "Counseling services",
                "Suicide prevention",
                "Mental health institutions",
            ],
        },
        "T23": {
            "name_en": "School Education",
            "name_bn": "স্কুল শিক্ষা",
            "subtopics": [
                "Primary & secondary curriculum",
                "Public examinations (PSC, JSC, SSC)",
                "Textbooks (NCTB)",
                "Teacher training",
                "School admission",
            ],
        },
        "T24": {
            "name_en": "Higher Education",
            "name_bn": "উচ্চশিক্ষা",
            "subtopics": [
                "Universities (public & private)",
                "Admission tests",
                "Degree programs",
                "Research & grants",
                "Scholarships for higher studies",
            ],
        },
        "T25": {
            "name_en": "Vocational Skills",
            "name_bn": "কর্মমুখী শিক্ষা ও দক্ষতা",
            "subtopics": [
                "Technical education",
                "Skill development programs",
                "IT & computer skills",
                "Language courses",
                "Apprenticeship",
            ],
        },
        "T26": {
            "name_en": "Scholarships",
            "name_bn": "বৃত্তি",
            "subtopics": [
                "Government scholarships",
                "Merit-based scholarships",
                "Overseas scholarships",
                "Application process",
                "Eligibility & renewal",
            ],
        },
        "T27": {
            "name_en": "Careers",
            "name_bn": "ক্যারিয়ার",
            "subtopics": [
                "Job markets",
                "Government jobs (B PSC, BCS)",
                "Private sector jobs",
                "Resume & interview",
                "Career counseling",
            ],
        },
        "T28": {
            "name_en": "Labour Rights",
            "name_bn": "শ্রম অধিকার",
            "subtopics": [
                "Labor law",
                "Minimum wage",
                "Working conditions",
                "Trade unions",
                "Occupational safety",
            ],
        },
        "T29": {
            "name_en": "Migration",
            "name_bn": " অভিবাসন",
            "subtopics": [
                "Overseas employment",
                "Passport & visa",
                "Remittance",
                "Migration risks & protection",
                "Reintegration of returnees",
            ],
        },
        "T30": {
            "name_en": "Bengali Language & Grammar",
            "name_bn": "বাংলা ভাষা ও ব্যাকরণ",
            "subtopics": [
                "Bangla alphabet & script",
                "Grammar rules",
                "Spelling & orthography",
                "Punctuation",
                "Standard vs colloquial",
            ],
        },
        "T31": {
            "name_en": "Bengali Literature",
            "name_bn": "বাংলা সাহিত্য",
            "subtopics": [
                "Classical literature",
                "Modern literature",
                "Poets & writers",
                "Novels & short stories",
                "Rabindranath Tagore & Nazrul",
            ],
        },
        "T32": {
            "name_en": "Dialects/Banglish/Translation",
            "name_bn": "উপভাষা/বাংলিশ/অনুবাদ",
            "subtopics": [
                "Regional dialects (Sylheti, Chittagonian, etc.)",
                "Banglish transliteration",
                "Bangla-English translation",
                "Language variation",
                "Dialect preservation",
            ],
        },
        "T33": {
            "name_en": "Culture & Heritage",
            "name_bn": "সংস্কৃতি ও ঐতিহ্য",
            "subtopics": [
                "Festivals (Pohela Boishakh, etc.)",
                "Music & dance",
                "Arts & crafts",
                "Cultural institutions",
                "Intangible heritage",
            ],
        },
        "T34": {
            "name_en": "Religion & Harmony",
            "name_bn": "ধর্ম ও সম্প্রীতি",
            "subtopics": [
                "Islam in Bangladesh",
                "Hinduism & other religions",
                "Religious festivals",
                "Communal harmony",
                "Religious institutions",
            ],
        },
        "T35": {
            "name_en": "Society & Communities",
            "name_bn": "সমাজ ও সম্প্রদায়",
            "subtopics": [
                "Family structure",
                "Social customs",
                "Community organizations",
                "Social stratification",
                "NGOs & civil society",
            ],
        },
        "T36": {
            "name_en": "Rights & Inclusion",
            "name_bn": "অধিকার ও অন্তর্ভুক্তি",
            "subtopics": [
                "Women's rights",
                "Children's rights",
                "Person with disabilities",
                "Ethnic minorities",
                "LGBTQ+ rights (contextual)",
            ],
        },
        "T37": {
            "name_en": "Tourism",
            "name_bn": "পর্যটন",
            "subtopics": [
                "Tourist destinations",
                "Heritage sites",
                "Hotels & accommodation",
                "Travel tips",
                "Tourism police",
            ],
        },
        "T38": {
            "name_en": "Transport",
            "name_bn": "পরিবহন",
            "subtopics": [
                "Road transport",
                "Railways",
                "Water transport",
                "Aviation",
                "Traffic rules & licenses",
            ],
        },
        "T39": {
            "name_en": "Land & Housing",
            "name_bn": "ভূমি ও আবাস",
            "subtopics": [
                "Land ownership & deeds",
                "Land registration",
                "Housing schemes",
                "Property disputes",
                "Land survey",
            ],
        },
        "T40": {
            "name_en": "Energy",
            "name_bn": "বিদ্যুৎ ও জ্বালানি",
            "subtopics": [
                "Electricity generation",
                "Gas & petroleum",
                "Renewable energy",
                "Load shedding",
                "Energy billing",
            ],
        },
        "T41": {
            "name_en": "Water & Sanitation",
            "name_bn": "পানি ও স্যানিটেশন",
            "subtopics": [
                "Drinking water",
                "Sanitation & toilets",
                "Waste management",
                "Arsenic contamination",
                "Water supply boards",
            ],
        },
        "T42": {
            "name_en": "Environment & Biodiversity",
            "name_bn": "পরিবেশ ও জৈববৈচিত্র্য",
            "subtopics": [
                "Forests & wildlife",
                "Pollution",
                "Wetlands & rivers",
                "Endangered species",
                "Environmental law",
            ],
        },
        "T43": {
            "name_en": "Climate & Disasters",
            "name_bn": "জলবায়ু ও দুর্যোগ",
            "subtopics": [
                "Cyclones & storms",
                "Floods & river erosion",
                "Climate change impacts",
                "Disaster management",
                "Shelter & early warning",
            ],
        },
        "T44": {
            "name_en": "Digital Literacy",
            "name_bn": "ডিজিটল সাক্ষরতা",
            "subtopics": [
                "Basic computer skills",
                "Internet use",
                "Mobile phone use",
                "Online safety basics",
                "Digital inclusion",
            ],
        },
        "T45": {
            "name_en": "Cybersecurity & Privacy",
            "name_bn": "সাইবার নিরাপত্তা ও গোপনীয়তা",
            "subtopics": [
                "Online fraud & scams",
                "Data privacy",
                "Social media safety",
                "Cyber law (ICT Act)",
                "Password & account security",
            ],
        },
        "T46": {
            "name_en": "Software/AI/IoT",
            "name_bn": "সফটওয়্যার/এআই/আইওটি",
            "subtopics": [
                "Software industry",
                "Artificial intelligence",
                "Internet of Things",
                "Freelancing & outsourcing",
                "Tech startups",
            ],
        },
        "T47": {
            "name_en": "Industry",
            "name_bn": "শিল্প",
            "subtopics": [
                "Garments & textiles",
                "Pharmaceuticals",
                "Shipbuilding",
                "Leather & footwear",
                "Industrial policy",
            ],
        },
        "T48": {
            "name_en": "Science & Mathematics",
            "name_bn": "বিজ্ঞান ও গণিত",
            "subtopics": [
                "Basic science",
                "Mathematics education",
                "Scientific research",
                "Science museums",
                "STEM careers",
            ],
        },
        "T49": {
            "name_en": "Sports",
            "name_bn": "খেলাধুলা",
            "subtopics": [
                "Cricket",
                "Football",
                "Traditional games",
                "National sports bodies",
                "Sports events",
            ],
        },
        "T50": {
            "name_en": "Media Literacy & Fact-checking",
            "name_bn": "মিডিয়া সাক্ষরতা ও তথ্য যাচাই",
            "subtopics": [
                "News sources",
                "Fake news & misinformation",
                "Fact-checking methods",
                "Media ethics",
                "Digital media literacy",
            ],
        },
    },
}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "taxonomy.json")
    out = os.path.abspath(out)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(TAXONOMY, f, ensure_ascii=False, indent=2)
    print(f"Wrote {out} with {len(TAXONOMY['topics'])} topics")
