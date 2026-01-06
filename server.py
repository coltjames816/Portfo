from flask import Flask,render_template,url_for,request,redirect
import csv

app = Flask(__name__)


@app.route("/")
def landing():
    return render_template('index.html')

@app.route('/index.html')
def home():
    return  render_template('index.html')

@app.route('/about.html')
def about():
    return  render_template('about.html')

@app.route('/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/works.html')
def works():
    return render_template('works.html')

@app.route('/work.html')
def work():
    return render_template('work.html')

@app.route('/thankyou.html')
def thankyou():
   return render_template('thankyou.html')

@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
  if request.method == 'POST':
    try:
        data = request.form.to_dict()
        write_to_csv(data)
        return redirect('thankyou.html')
    except:
       return "did not save to the database"
  else:
    return 'Something went wrong!'
    # the code below is executed if the request method
    # was GET or the credentials were invalid
    # return render_template('login.html', error=error)
    

# Write contact information to .txt file
def write_to_file(data):
   with open('database.txt',mode='a') as database:
      email = data["email"]
      subject = data["subject"]
      message = data["message"]
      file = database.write(f'\n{email},{subject},{message}')

# write to CSV file
def write_to_csv(data):
   with open('database.csv',mode='a') as database2:
      email = data["email"]
      subject = data["subject"]
      message = data["message"]
      csv_writer = csv.writer(database2,delimiter=',',quotechar='"',quoting=csv.QUOTE_MINIMAL)
      csv_writer.writerow([email,subject,message])

if __name__ == "__main__":
    app.run(debug=True)

