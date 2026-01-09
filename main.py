from pyscript import Element
from browser import document, html

# List of subjects and tuple of units
subjects = ["Mathematics", "Science", "English", "Social Studies", "ICT", "Physical Education"]
units = (3, 3, 3, 2, 3, 2)  # Corresponding units for each subject

def calculate_grades():
    try:
       
        first_name = Element('firstName').value
        last_name = Element('lastName').value
        
        
        grades = [
            float(Element('math').value),
            float(Element('science').value),
            float(Element('english').value),
            float(Element('socialStudies').value),
            float(Element('ict').value),
            float(Element('physicalEducation').value)
        ]
        
        
        total_weighted_score = 0
        total_units = sum(units)
        
        for i in range(len(subjects)):
            total_weighted_score += grades[i] * units[i]
        
        general_average = total_weighted_score / total_units
        
        
        if general_average > 74:
            status = "PASSED"
            status_color = "success"
            status_bg = "alert-success"
        else:
            status = "FAILED"
            status_color = "danger"
            status_bg = "alert-danger"
        
        
        results = f"""
        <div class="card border-{status_color}">
            <div class="card-header bg-{status_color} text-white">
                <h4>Grade Report for {first_name} {last_name}</h4>
            </div>
            <div class="card-body">
                <h5>Grade Summary:</h5>
                <table class="table table-striped">
                    <thead>
                        <tr>
                            <th>Subject</th>
                            <th>Units</th>
                            <th>Grade</th>
                        </tr>
                    </thead>
                    <tbody>
        """
        
        
        for i in range(len(subjects)):
            results += f"""
                        <tr>
                            <td>{subjects[i]}</td>
                            <td>{units[i]}</td>
                            <td>{grades[i]:.2f}</td>
                        </tr>
            """
        
        results += f"""
                    </tbody>
                </table>
                <div class="alert {status_bg}">
                    <strong>General Weighted Average: {general_average:.2f}</strong>
                </div>
                <div class="alert {status_bg}">
                    <h5><strong>Status: {status}</strong></h5>
                </div>
            </div>
        </div>
        """
        
        
        Element('results').element.innerHTML = results
        
    except ValueError:
        Element('results').element.innerHTML = """
        <div class="alert alert-danger">
            Please fill in all fields with valid numbers between 0 and 100.
        </div>
        """


document['calculate'].bind('click', calculate_grades)



