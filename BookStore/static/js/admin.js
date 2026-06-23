function showSection(sectionId){

    let sections =
        document.querySelectorAll('.content-section');

    sections.forEach(function(section){
        section.classList.remove('active-section');
    });

    const target =
        document.getElementById(sectionId);

    if(target){
        target.classList.add('active-section');
    }
}

/* =====================================
   LIBRI
===================================== */

// MODIFICA LIBRO

const modificaModal =
document.getElementById('modificaLibroModal');

if(modificaModal){

    modificaModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        const titolo =
        button.getAttribute('data-titolo');

        const autore =
        button.getAttribute('data-autore');

        const genere =
        button.getAttribute('data-genere');

        const descrizione =
        button.getAttribute('data-descrizione');
        console.log("MODIFICA LIBRO");
console.log(id);
console.log(titolo);
console.log(autore);
console.log(genere);
console.log(descrizione);

        document.getElementById('edit-id').value = id;
        document.getElementById('edit-titolo').value = titolo;
        document.getElementById('edit-autore').value = autore;
        document.getElementById('edit-genere').value = genere;
        document.getElementById('edit-descrizione').value = descrizione;
        document.getElementById('edit-prezzo').value = button.getAttribute('data-prezzo');
        document.getElementById('edit-copertina').value=

        document.getElementById('formModifica').action =
        '/admin/libri/modifica/' + id;

        console.log("MODIFICA LIBRO");


    });

}

// ELIMINA LIBRO

const eliminaModal =
document.getElementById('eliminaLibroModal');

if(eliminaModal){

    eliminaModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        const titolo =
        button.getAttribute('data-titolo');

        document.getElementById(
            'deleteBookTitle'
        ).innerText = titolo;

        document.getElementById(
            'formElimina'
        ).action =
        '/admin/libri/elimina/' + id;

    });

}

/* =====================================
   EVENTI
===================================== */

// MODIFICA EVENTO

const modificaEventoModal =
document.getElementById('modificaEventoModal');

if(modificaEventoModal){

    modificaEventoModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        document.getElementById(
            'edit-evento-id'
        ).value = id;

        document.getElementById(
            'edit-evento-titolo'
        ).value =
        button.getAttribute('data-titolo');

        document.getElementById(
            'edit-evento-data'
        ).value =
        button.getAttribute('data-data');

        document.getElementById(
            'edit-evento-luogo'
        ).value =
        button.getAttribute('data-luogo');

        document.getElementById(
            'edit-evento-descrizione'
        ).value =
        button.getAttribute('data-descrizione');

        document.getElementById(
            'formModificaEvento'
        ).action =
        '/admin/eventi/modifica/' + id;

    });

}

// ELIMINA EVENTO

const eliminaEventoModal =
document.getElementById('eliminaEventoModal');

if(eliminaEventoModal){

    eliminaEventoModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        const titolo =
        button.getAttribute('data-titolo');

        document.getElementById(
            'deleteEventoTitle'
        ).innerText = titolo;

        document.getElementById(
            'formEliminaEvento'
        ).action =
        '/admin/eventi/elimina/' + id;

    });

}

/* =====================================
   WORKSHOP
===================================== */

// MODIFICA WORKSHOP

const modificaWorkshopModal =
document.getElementById('modificaWorkshopModal');

if(modificaWorkshopModal){

    modificaWorkshopModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        document.getElementById(
            'edit-workshop-id'
        ).value = id;

        document.getElementById(
            'edit-workshop-titolo'
        ).value =
        button.getAttribute('data-titolo');

        document.getElementById(
            'edit-workshop-data'
        ).value =
        button.getAttribute('data-data');

        document.getElementById(
            'edit-workshop-luogo'
        ).value =
        button.getAttribute('data-luogo');

        document.getElementById(
            'edit-workshop-descrizione'
        ).value =
        button.getAttribute('data-descrizione');

        document.getElementById(
            'formModificaWorkshop'
        ).action =
        '/admin/workshop/modifica/' + id;

    });

}

// ELIMINA WORKSHOP

const eliminaWorkshopModal =
document.getElementById('eliminaWorkshopModal');

if(eliminaWorkshopModal){

    eliminaWorkshopModal.addEventListener(
    'show.bs.modal',
    function(event){

        const button =
        event.relatedTarget;

        const id =
        button.getAttribute('data-id');

        const titolo =
        button.getAttribute('data-titolo');

        document.getElementById(
            'deleteWorkshopTitle'
        ).innerText = titolo;

        document.getElementById(
            'formEliminaWorkshop'
        ).action =
        '/admin/workshop/elimina/' + id;

    });

}

//GRAFICO CHART DELLE VENDITE
const grafico =
document.getElementById('graficoVendite');

if(grafico){

    new Chart(grafico, {

        type: 'line',

        data: {
            labels: giorni,
            datasets: [{
                label: 'Incasso Giornaliero',
                data: incassi
            }]
        }

    });

}