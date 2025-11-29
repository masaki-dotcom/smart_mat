<template>
  <div
    v-if="loading"
    class="fixed inset-0 flex items-center justify-center bg-gray-100 z-[9999] loader-background"
  >
    <div class="loader"></div>
  </div>
</template>

<script setup lang="ts">
import { useLoading } from '~/composables/useLoading'

const { loading } = useLoading()
</script>

<style scoped>
.loader {
  border: 6px solid #f3f3f3;
  border-top: 6px solid #3498db;
  border-radius: 50%;
  width: 70px;
  height: 70px;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loader-background {
  z-index: 9999;
  position: fixed;
  background: rgba(0,0,0,0.5); /* 👈 半透明黒に変更 */
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
}
</style>
