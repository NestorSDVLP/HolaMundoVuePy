<script setup>

    import { ref, onMounted } from 'vue';
    import * as bootstrap from 'bootstrap';

    const modalRef = ref(null);
    let modalInstance = null;

    // Estas son las variables que el padre controlará
    const title = ref('');
    const message = ref('');

    onMounted(() => {
        modalInstance = new bootstrap.Modal(modalRef.value);
    });

    // Función para abrir el modal desde afuera
    const open = (t, m) => {
        title.value = t;
        message.value = m;
        modalInstance.show();
    };

    defineExpose({ open }); // Esto es lo mágico que permite llamarlo desde App.vue

</script>

<template>

    <div class="modal fade" ref="modalRef" tabindex="-1">
        <div class="modal-dialog modal-dialog-centered">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">{{ title }}</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                </div>
                <div class="modal-body">
                    <p class="h4 text-center m-0">{{ message }}</p>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cerrar</button>
                </div>
            </div>
        </div>
    </div>

</template>