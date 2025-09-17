// Declare the lucide variable
const lucide = {
  createIcons: () => {
    // Placeholder for Lucide icon creation logic
    console.log("Lucide icons created")
  },
}

// Initialize Lucide icons
document.addEventListener("DOMContentLoaded", () => {
  lucide.createIcons()

  // Auto-hide flash messages after 5 seconds
  setTimeout(() => {
    const flashMessages = document.getElementById("flash-messages")
    if (flashMessages) {
      flashMessages.style.opacity = "0"
      flashMessages.style.transform = "translateX(100%)"
      setTimeout(() => flashMessages.remove(), 300)
    }
  }, 5000)
})

// Toggle password visibility
function togglePassword() {
  const passwordInput = document.getElementById("password")
  const eyeIcon = document.getElementById("eye-icon")

  if (passwordInput.type === "password") {
    passwordInput.type = "text"
    eyeIcon.setAttribute("data-lucide", "eye-off")
  } else {
    passwordInput.type = "password"
    eyeIcon.setAttribute("data-lucide", "eye")
  }

  lucide.createIcons()
}

// Toggle dropdown menus
function toggleDropdown(customerId) {
  const dropdown = document.getElementById(`dropdown-${customerId}`)
  const allDropdowns = document.querySelectorAll('[id^="dropdown-"]')

  // Close all other dropdowns
  allDropdowns.forEach((d) => {
    if (d !== dropdown) {
      d.classList.add("hidden")
    }
  })

  // Toggle current dropdown
  dropdown.classList.toggle("hidden")
}

// Close dropdowns when clicking outside
document.addEventListener("click", (event) => {
  if (!event.target.closest('[onclick^="toggleDropdown"]')) {
    const allDropdowns = document.querySelectorAll('[id^="dropdown-"]')
    allDropdowns.forEach((d) => d.classList.add("hidden"))
  }
})

// Form validation
function validateForm(formId) {
  const form = document.getElementById(formId)
  const requiredFields = form.querySelectorAll("[required]")
  let isValid = true

  requiredFields.forEach((field) => {
    if (!field.value.trim()) {
      field.classList.add("border-red-500")
      isValid = false
    } else {
      field.classList.remove("border-red-500")
    }
  })

  return isValid
}

// Search functionality
function handleSearch() {
  const searchInput = document.querySelector('input[name="search"]')
  const statusSelect = document.querySelector('select[name="status"]')

  if (searchInput) {
    searchInput.addEventListener(
      "input",
      debounce(function () {
        this.form.submit()
      }, 500),
    )
  }

  if (statusSelect) {
    statusSelect.addEventListener("change", function () {
      this.form.submit()
    })
  }
}

// Debounce function for search
function debounce(func, wait) {
  let timeout
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout)
      func(...args)
    }
    clearTimeout(timeout)
    timeout = setTimeout(later, wait)
  }
}

// Initialize search functionality
document.addEventListener("DOMContentLoaded", handleSearch)

// Confirm delete actions
function confirmDelete(message = "Are you sure you want to delete this item?") {
  return confirm(message)
}

// Loading states for forms
function showLoading(buttonElement) {
  buttonElement.disabled = true
  buttonElement.innerHTML = '<i data-lucide="loader-2" class="w-4 h-4 inline mr-2 animate-spin"></i>Loading...'
  lucide.createIcons()
}

function hideLoading(buttonElement, originalText) {
  buttonElement.disabled = false
  buttonElement.innerHTML = originalText
  lucide.createIcons()
}

// Auto-save functionality for forms
function autoSave(formId) {
  const form = document.getElementById(formId)
  if (!form) return

  const inputs = form.querySelectorAll("input, select, textarea")
  inputs.forEach((input) => {
    input.addEventListener("change", function () {
      localStorage.setItem(`${formId}_${this.name}`, this.value)
    })

    // Restore saved values
    const savedValue = localStorage.getItem(`${formId}_${input.name}`)
    if (savedValue && !input.value) {
      input.value = savedValue
    }
  })
}

// Clear auto-saved data after successful form submission
function clearAutoSave(formId) {
  const form = document.getElementById(formId)
  if (!form) return

  const inputs = form.querySelectorAll("input, select, textarea")
  inputs.forEach((input) => {
    localStorage.removeItem(`${formId}_${input.name}`)
  })
}

// Mobile menu toggle
function toggleMobileMenu() {
  const mobileMenu = document.getElementById("mobile-menu")
  if (mobileMenu) {
    mobileMenu.classList.toggle("hidden")
  }
}

// Format currency inputs
function formatCurrency(input) {
  let value = input.value.replace(/[^\d.]/g, "")
  if (value) {
    value = Number.parseFloat(value).toFixed(2)
    input.value = value
  }
}

// Initialize currency formatting
document.addEventListener("DOMContentLoaded", () => {
  const currencyInputs = document.querySelectorAll('input[name="deal_value"]')
  currencyInputs.forEach((input) => {
    input.addEventListener("blur", function () {
      formatCurrency(this)
    })
  })
})
