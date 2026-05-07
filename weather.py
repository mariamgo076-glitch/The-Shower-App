import requests
import smtplib


def send_test_email(receiver_email,content):
    
    my_email = "your_email@gmail.com"
    app_password = "REMOVED_FOR_SECURITY" 
   

    
    subject = ""
    body =content
    
    
    message = f"Subject: {subject}\n\n{body}"

    try:
        
        server = smtplib.SMTP("smtp.gmail.com", 587)
        
       
        server.starttls()
        
        
        server.login(my_email, app_password)
        
         
        server.sendmail(my_email, receiver_email, message.encode('utf-8')) 
        
        print("✅ email sent successfully!")
        
     
        server.quit()

    except Exception as e:
        print(f"❌ there is a problem: {e}")


def get_weather(city): # 1. ضفنا الـ city هنا كـ Parameter
    api_key = "API_KEY = PLACEHOLDER" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            
            return f"Weather in {city}: {temp}°C, {desc}"
        
        elif response.status_code == 404:
            return "Error: City not found!"
        else:
            return f"Error: {data.get('message')}"

    except Exception as e:
        return f"Connection Error: {e}"

