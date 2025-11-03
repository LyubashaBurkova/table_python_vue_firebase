<template>
  <div>
    <table border="1">
      <thead>
        <tr>
          <th>Name</th>
          <th>Value</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(item, index) in items" :key="index">
          <td><input v-model="item.name" /></td>
          <td><input v-model="item.value" /></td>
        </tr>
      </tbody>
    </table>
    <button @click="saveData">Сохранить</button>
  </div>
</template>

<script setup lang="ts">
import { reactive, onMounted } from 'vue'
import axios from 'axios'

interface Item {
  id?: number
  name: string
  value: string
}

const items = reactive<Item[]>([])

onMounted(async () => {
  const res = await axios.get<Item[]>('http://localhost:8000/api/data')
  items.push(...res.data)
})

const saveData = async () => {
  await axios.post('http://localhost:8000/api/data', items)
  alert('Сохранено!')
}
</script>
