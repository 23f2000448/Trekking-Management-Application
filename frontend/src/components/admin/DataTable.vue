<template>
  <div class="trek-container">
    <table class="trek-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Trek Name</th>
          <th>Location</th>
          <th>Difficulty</th>
          <th>Slots</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="trek in treks" :key="trek.id">
          <td>{{ trek.id }}</td>
          <td>{{ trek.name }}</td>
          <td>{{ trek.location }}</td>
          <td>{{ trek.difficulty }}</td>
          <td>{{ trek.slots }}</td>
          <td>{{ trek.status }}</td>

          <td class="actions">
            <button @click="$emit('edit', trek.id)">
              EDIT
            </button>

            <button @click="$emit('delete', trek.id)">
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
  treks: {
    type: Array,
    required: true
  }
});

defineEmits(['edit', 'delete']);
</script>
