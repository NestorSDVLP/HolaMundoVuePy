<script setup>

  import { ref } from 'vue'
  import BaseModal from '@/shared/components/BaseModal.vue';

  const nombre = ref('')
  const modalRef = ref(null); // Referencia al componente hijo

  const enviarSaludo = async () => {
    
    if (!nombre.value) {
      modalRef.value.open("Atención", "¡El nombre no puede estar vacío!");
      return;
    }
    
    try {
      const res = await fetch(`http://127.0.0.1:8000/api/saludo/${nombre.value}`);
      const data = await res.json();
      modalRef.value.open("Saludo del Backend", data.mensaje);
    } catch (err) {
      modalRef.value.open("Error", "No pude conectar con Python.");
    }

  }

</script>

<template>

  <section class="my-5 py-5">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-4">
          <h1 class="text-center mb-4">HolaMundoVuePy</h1>
          <div class="mb-3">
            <!-- v-model enlaza el input con la variable 'nombre' -->
            <input v-model="nombre" type="text" class="form-control" placeholder="Escribe tu nombre">
          </div>
          <!-- @click ejecuta la función -->
          <button @click="enviarSaludo" class="btn btn-primary w-100">Saludar</button>
          
          <!-- Incluimos el componente modal vinculado por ref -->
          <BaseModal ref="modalRef" />
        </div>
      </div>
    </div>
  </section>

</template>
