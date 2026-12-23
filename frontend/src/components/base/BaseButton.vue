<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  to: [String, Object],
  type: { type: String, default: 'button' },
  variant: {
    type: String,
    default: 'primary',
    validator: (value) => ['primary', 'outline'].includes(value),
  },
  disabled: Boolean,
  loading: Boolean,
})

// Disabled links must also block keyboard and middle-click navigation.
const control = computed(() => {
  const disabled = props.disabled || props.loading
  if (props.to && !disabled) return { is: RouterLink, attrs: { to: props.to } }
  return { is: 'button', attrs: { type: props.type, disabled } }
})
</script>

<template>
  <component
    :is="control.is"
    v-bind="control.attrs"
    class="base-button"
    :class="variant"
    :aria-busy="loading"
  >
    <span v-if="loading" class="spinner-border spinner-border-sm" aria-hidden="true"></span>
    <slot />
  </component>
</template>

<style scoped>
.base-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
  min-height: 44px;
  padding: var(--space-sm) var(--space-lg);
  border: 1px solid var(--color-primary);
  border-radius: var(--radius-md);
  font: 600 1rem var(--font-sans);
  text-decoration: none;
  background: var(--color-primary);
  color: var(--color-surface);
}

.outline {
  background: transparent;
  color: var(--color-primary);
}

.base-button:hover:not(:disabled) {
  background: var(--color-primary-dark);
  border-color: var(--color-primary-dark);
  color: var(--color-surface);
}

.base-button:focus-visible {
  outline: 3px solid var(--color-primary);
  outline-offset: 3px;
}

.base-button:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}
</style>
