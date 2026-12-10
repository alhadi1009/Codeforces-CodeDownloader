document.addEventListener("DOMContentLoaded", () => {

    console.log('hello world!');

    document.querySelectorAll(".cntpdf").forEach((parameter) => {

        parameter.addEventListener('click', function () {
           
            fetch(this.dataset.pdfUrl, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": document.querySelector(
                        '#csrf-form [name="csrfmiddlewaretoken"]'
                    ).value
                },
                body: JSON.stringify({
                    code: this.dataset.codePdf,
                    name: this.dataset.problemName
                })
            })
                .then(response => {
                    if (!response.ok) {
                        throw new Error("PDF generation failed: " + response.status);
                    }

                    return response.blob();
                })
                .then(blob => {
                    const url = URL.createObjectURL(blob);

                    const a = document.createElement("a");
                    a.href = url;
                    a.download = this.dataset.downname + ".pdf";

                    document.body.appendChild(a);
                    a.click();
                    a.remove();

                    setTimeout(() => URL.revokeObjectURL(url), 5000);
                    const counter = this.nextElementSibling;
                    console.log(counter)
                    counter.innerHTML = parseInt(counter.innerHTML.trim()) + 1;
                    //Add patch method for  update your server ;
                    if(counter.dataset.issave ==='True')
                    {
                        fetch('/UpdatePDFCount/', {
                            method: 'PATCH',
                            body: JSON.stringify({
                                id: counter.dataset.id,
                            })
                        }).then(response => {
                            if (!response.ok) {
                                counter.innerHTML = parseInt(counter.innerHTML.trim()) - 1;

                            }
                        })
                            .catch(error => console.error(error));
                    }
                    







                })
                .catch(error => {
                    console.error("PDF Download Error:", error);
                });


        });

    });
    document.querySelectorAll('.cntfile').forEach((paramater)=>{
        paramater.addEventListener('click',function(){
           

            fetch(this.dataset.fileUrl, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": document.querySelector(
                        '#csrf-form [name="csrfmiddlewaretoken"]'
                    ).value
                },
                body: JSON.stringify({
                    code: this.dataset.codeFile,
                    name: this.dataset.downname,
                    language: this.dataset.language
                })
            })
                .then(response => {
                    if (!response.ok) {
                        throw new Error("File download failed: " + response.status);
                    }

                    const extension = response.headers.get("X-File-Extension");
                    return response.blob().then(blob => ({ blob, extension }));
                })
                .then(({ blob, extension }) => {
                    const url = URL.createObjectURL(blob);

                    const a = document.createElement("a");
                    a.href = url;
                    a.download = this.dataset.downname + "." + extension;

                    document.body.appendChild(a);
                    a.click();
                    a.remove();

                    setTimeout(() => URL.revokeObjectURL(url), 5000);
                    const counter = this.nextElementSibling;
                    console.log(counter)
                    counter.innerHTML = parseInt(counter.innerHTML.trim()) + 1;
                    //Add patch method for  update your server ;
                    if (counter.dataset.issave === 'True') {
                        fetch('/UpdateFILECount/', {
                            method: 'PATCH',
                            body: JSON.stringify({
                                id: counter.dataset.id,
                            })
                        }).then(response => {
                            if (!response.ok) {
                                counter.innerHTML = parseInt(counter.innerHTML.trim()) - 1;

                            }
                        })
                            .catch(error => console.error(error));
                    }
                })
                .catch(error => console.error("File Download Error:", error));
        });

    });
    

document.querySelectorAll('.addnote').forEach((paramater)=>{
    if (paramater.dataset.issave ==="True")
    {
        paramater.addEventListener('click', function () {
            const subId = this.dataset.code;
            console.log(subId);
            fetch(`/gateNotes/${this.dataset.code}/`).then(response => response.json())
                .then(result => {
                    //write next code
                    console.log(result)


                    const popup = document.querySelector('#notesPopup');

                    const form = `
<div class="supers">
   <div class="cross"><h5>Previous Notes</h5>
   <h3 id="cancelbtn">Del</h3>
   </div>
    

    <div id="previousNotes"></div>

    <form id="editForm" >
        <h6>Your Comment</h6>
        <textarea name="post" placeholder="Write here!" id="editarea"></textarea>
        <br>
        <button class="btn" type="submit" id="valuesubmit">Done</button>
    </form>

</div>`;

                    popup.innerHTML = form;
                    popup.classList.remove('hidden');

                    const previousNotes = document.querySelector('#previousNotes');

                    result.forEach(note => {
                        const div = document.createElement('div');
                        div.classList.add('notedecoration');

                        const p = document.createElement('p');
                        p.textContent = note.fields.Notes;
                        p.classList.add('paradeco');

                        const [date, time] = note.fields.Date.split('T');

                        const small1 = document.createElement('small');
                        small1.textContent = date;

                        const small2 = document.createElement('small');
                        small2.textContent = time.replace('Z', '');
                        div.appendChild(p);
                        const div2 = document.createElement('div');
                        div2.classList.add('decosmall');
                        div2.appendChild(small2);
                        div2.appendChild(small1);

                        div.append(div2);


                        previousNotes.appendChild(div);

                    });
                    document.querySelector("#editForm").addEventListener('submit', function (e) {

                        e.preventDefault();
                        console.log("Working!");

                        if (document.querySelector("#editarea").value != "") {
                            const div = document.createElement('div');
                            div.classList.add('notedecoration');

                            const p = document.createElement('p');
                            p.textContent = document.querySelector("#editarea").value;
                            p.classList.add('paradeco');

                            const dateTime = new Date().toISOString();
                            const [date, time] = dateTime.split('T');

                            const small1 = document.createElement('small');
                            small1.textContent = date;

                            const small2 = document.createElement('small');
                            small2.textContent = time.replace('Z', '').split('.')[0];

                            const div2 = document.createElement('div');
                            div2.classList.add('decosmall');

                            div2.appendChild(small2);
                            div2.appendChild(small1);

                            div.appendChild(p);
                            div.append(div2);

                            previousNotes.appendChild(div);
                            // call api for post 

                            fetch(`/collectNotes/`, {
                                method: 'POST',
                                body: JSON.stringify({
                                    subId: subId,
                                    note: document.querySelector("#editarea").value,
                                })
                            }).then(response => response.json()).then(result => { console.log(result); }).catch(error => {
                                console.log(error);
                            })

                            document.querySelector("#editarea").value = "";
                        }

                    });
                    document.querySelector('#cancelbtn').addEventListener('click', function () {
                        popup.classList.add('hidden');
                    })


                }).catch(error => {
                    console.log(error);
                })

        });

    }
   
});



});