async function predictSalary(){

let experience = document.getElementById("experience").value
let education = document.getElementById("education").value
let skills = document.getElementById("skills").value

let response = await fetch("http://127.0.0.1:5000/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
experience:experience,
education:education,
skills:skills
})

})

let data = await response.json()

document.getElementById("result").innerHTML =
"Predicted Salary: ₹ " + data.predicted_salary

}