# utils/course_recommender.py

COURSE_RECOMMENDATIONS = {
    "Software Engineer": [
        {"title": "CS50's Introduction to Computer Science", "platform": "edX", "link": "https://www.edx.org/course/introduction-computer-science-harvardx-cs50x"},
        {"title": "Software Engineering: Introduction", "platform": "Coursera", "link": "https://www.coursera.org/learn/software-engineering-introduction"},
        {"title": "Clean Code and Agile Software Development", "platform": "Udemy", "link": "https://www.udemy.com/course/agile-software-development-clean-code/"}
    ],
    "Software Developer": [
        {"title": "IBM Full Stack Software Developer Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/ibm-full-stack-cloud-developer"},
        {"title": "Python for Everybody Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/python"},
        {"title": "The Web Developer Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/the-web-developer-bootcamp/"}
    ],
    "Web Developer": [
        {"title": "Meta Front-End Developer Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/meta-front-end-developer"},
        {"title": "The Complete 2024 Web Development Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/the-complete-web-development-bootcamp/"},
        {"title": "Responsive Web Design Certification", "platform": "freeCodeCamp", "link": "https://www.freecodecamp.org/learn/2022/responsive-web-design/"}
    ],
    "Database Developer": [
        {"title": "PostgreSQL for Everybody Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/postgresql-for-everybody"},
        {"title": "The Ultimate MySQL Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/the-ultimate-mysql-bootcamp-go-from-sql-beginner-to-expert/"},
        {"title": "Introduction to Databases", "platform": "Coursera", "link": "https://www.coursera.org/learn/introduction-to-databases"}
    ],
    "Network Security Engineer": [
        {"title": "Google Cybersecurity Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/google-cybersecurity"},
        {"title": "Cisco CCNA 200-301", "platform": "Udemy", "link": "https://www.udemy.com/course/ccna-complete/"},
        {"title": "Network Security Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/network-security"}
    ],
    "Technical Support": [
        {"title": "Google IT Support Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/google-it-support"},
        {"title": "Technical Support Fundamentals", "platform": "Coursera", "link": "https://www.coursera.org/learn/technical-support-fundamentals"},
        {"title": "IT Help Desk Professional", "platform": "Udemy", "link": "https://www.udemy.com/course/it-help-desk/"}
    ],
    "Software Quality Assurance (QA) / Testing": [
        {"title": "Software Testing and Automation Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/software-testing-automation"},
        {"title": "The Complete Software Testing Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/software-testing-bootcamp/"},
        {"title": "Selenium WebDriver with Java", "platform": "Udemy", "link": "https://www.udemy.com/course/selenium-real-time-examplesinterview-questions/"}
    ],
    "Systems Security Administrator": [
        {"title": "CompTIA Security+ Complete Course", "platform": "Udemy", "link": "https://www.udemy.com/course/securityplus/"},
        {"title": "IBM Cybersecurity Analyst Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/ibm-cybersecurity-analyst"},
        {"title": "System Administration and IT Infrastructure Services", "platform": "Coursera", "link": "https://www.coursera.org/learn/system-administration-it-infrastructure-services"}
    ],
    "CRM Technical Developer": [
        {"title": "Salesforce Developer Catalyst", "platform": "Salesforce Trailhead", "link": "https://trailhead.salesforce.com/"},
        {"title": "Complete Salesforce Certified Platform Developer I", "platform": "Udemy", "link": "https://www.udemy.com/course/salesforce-developer/"},
        {"title": "HubSpot CMS Hub for Developers", "platform": "HubSpot Academy", "link": "https://academy.hubspot.com/courses/cms-for-developers"}
    ],
    "Mobile Applications Developer": [
        {"title": "Meta Android Developer Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/meta-android-developer"},
        {"title": "iOS & Swift - The Complete iOS App Development Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/ios-13-app-development-bootcamp/"},
        {"title": "The Complete React Native Course", "platform": "Udemy", "link": "https://www.udemy.com/course/the-complete-react-native-and-redux-course/"}
    ],
    "Applications Developer": [
        {"title": "Java Programming and Software Engineering Fundamentals", "platform": "Coursera", "link": "https://www.coursera.org/specializations/java-programming"},
        {"title": "100 Days of Code: The Complete Python Pro Bootcamp", "platform": "Udemy", "link": "https://www.udemy.com/course/100-days-of-code/"},
        {"title": "C# Developers: Learn the Art of Writing Clean Code", "platform": "Udemy", "link": "https://www.udemy.com/course/csharp-clean-code/"}
    ],
    "UX Designer": [
        {"title": "Google UX Design Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/google-ux-design"},
        {"title": "User Experience Design Essentials", "platform": "Udemy", "link": "https://www.udemy.com/course/ui-ux-web-design-using-adobe-xd/"},
        {"title": "UI / UX Design Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/ui-ux-design"}
    ]
}

def get_recommendations(career):
    """Return a list of recommended courses for a given career."""
    if not career:
        return _default_courses()
        
    career_str = str(career).strip()
    
    # Direct match
    if career_str in COURSE_RECOMMENDATIONS:
        return COURSE_RECOMMENDATIONS[career_str]
        
    # Case-insensitive match
    for key in COURSE_RECOMMENDATIONS:
        if key.lower() == career_str.lower():
            return COURSE_RECOMMENDATIONS[key]
            
    return _default_courses()

def _default_courses():
    return [
        {"title": "Python for Everybody Specialization", "platform": "Coursera", "link": "https://www.coursera.org/specializations/python"},
        {"title": "Google IT Support Professional Certificate", "platform": "Coursera", "link": "https://www.coursera.org/professional-certificates/google-it-support"},
        {"title": "Introduction to Artificial Intelligence (AI)", "platform": "Coursera", "link": "https://www.coursera.org/learn/introduction-to-ai"}
    ]
