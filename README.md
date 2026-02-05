# ☁️ AWS Cloud AI Sentiment Analysis API

Project นี้คือการพัฒนาระบบ AI Microservice สำหรับวิเคราะห์ความรู้สึกจากข้อความ (Sentiment Analysis) โดยเน้นโครงสร้าง Infrastructure ที่ได้มาตรฐานบน Cloud Platform

## 🚀 Live Demo (ทดลองใช้งานจริง)
API เปิดให้ทดสอบการใช้งานจริงบน AWS EC2 (คลิกลิงก์เพื่อทดสอบ):
👉 **[Click to Test API: "I love coding"](http://52.76.41.72/analyze?text=I%20love%20coding%20and%20cloud%20computing)**

*(สามารถเปลี่ยนข้อความด้านหลัง `text=` เป็นประโยคภาษาอังกฤษอื่นๆ ได้)*

---

## 🛠 Architecture & Tech Stack
ระบบถูกออกแบบโดยเน้นความปลอดภัย (Security) และความสามารถในการขยายตัว (Scalability)

* **Cloud Infrastructure:** AWS (Amazon Web Services)
    * **Compute:** EC2 (Amazon Linux 2023)
    * **Network:** Custom VPC, Public/Private Subnet Design
    * **Security:** Security Groups (Firewall), SSH Key Pair Authentication
    * **IP Management:** Elastic IP (Static Public IP)
* **Containerization:** Docker (Isolated Environment)
* **Backend & AI:**
    * **Language:** Python 3.9
    * **Framework:** Flask (RESTful API)
    * **ML Library:** TextBlob (NLP)

## ⚙️ How it works (การทำงาน)
1.  User ส่ง Request ผ่าน HTTP GET มาที่ Server
2.  Traffic วิ่งผ่าน AWS Internet Gateway เข้าสู่ Public Subnet
3.  Docker Container รับ Request และส่งให้ Python Flask
4.  NLP Model ประมวลผลและส่งค่า JSON กลับไป (Positive/Negative)

---
*Created by Aphisak Panrit - CS Student & Cloud Enthusiast*
