<template>
  <div>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Email</th>
          <th>Contact</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="s in staff" :key="s.id">
          <td>{{ s.id }}</td>
          <td>{{ s.name }}</td>
          <td>{{ s.email }}</td>
          <td>{{ s.contact }}</td>
          <td>{{ s.status }}</td>

          <td>
            <button @click="$emit('edit', s.id)">
              EDIT
            </button>

            <button @click="$emit('delete', s.id)">
              DELETE
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({
  staff: {
    type: Array,
    required: true
  }
});

defineEmits(['edit', 'delete']);
</script>
