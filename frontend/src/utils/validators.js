import * as yup from 'yup'

export const loginSchema = yup.object({
  email: yup
    .string()
    .email('Invalid email address')
    .required('Email is required'),
  password: yup
    .string()
    .min(6, 'Password must be at least 6 characters')
    .required('Password is required'),
})

export const registerSchema = yup.object({
  username: yup
    .string()
    .min(3, 'Username must be at least 3 characters')
    .max(150, 'Username must be less than 150 characters')
    .matches(/^[\w.@+-]+$/, 'Username can only contain letters, numbers, and @/./+/-/_ characters')
    .required('Username is required'),
  email: yup
    .string()
    .email('Invalid email address')
    .required('Email is required'),
  password: yup
    .string()
    .min(8, 'Password must be at least 8 characters')
    .matches(/[a-z]/, 'Password must contain at least one lowercase letter')
    .matches(/[A-Z]/, 'Password must contain at least one uppercase letter')
    .matches(/[0-9]/, 'Password must contain at least one number')
    .required('Password is required'),
  confirmPassword: yup
    .string()
    .oneOf([yup.ref('password'), null], 'Passwords must match')
    .required('Please confirm your password'),
})

export const recipeSchema = yup.object({
  title: yup
    .string()
    .min(3, 'Title must be at least 3 characters')
    .max(200, 'Title must be less than 200 characters')
    .required('Title is required'),
  description: yup
    .string()
    .min(20, 'Description must be at least 20 characters')
    .max(2000, 'Description must be less than 2000 characters')
    .required('Description is required'),
  category_id: yup
    .number()
    .required('Category is required')
    .typeError('Please select a category'),
  prep_time: yup
    .number()
    .min(1, 'Prep time must be at least 1 minute')
    .max(1440, 'Prep time must be less than 24 hours')
    .required('Prep time is required')
    .typeError('Prep time must be a number'),
  cook_time: yup
    .number()
    .min(0, 'Cook time cannot be negative')
    .max(1440, 'Cook time must be less than 24 hours')
    .required('Cook time is required')
    .typeError('Cook time must be a number'),
  servings: yup
    .number()
    .min(1, 'Servings must be at least 1')
    .max(100, 'Servings must be less than 100')
    .required('Servings is required')
    .typeError('Servings must be a number'),
  difficulty: yup
    .string()
    .oneOf(['easy', 'medium', 'hard'], 'Invalid difficulty level')
    .required('Difficulty is required'),
  ingredients: yup
    .array()
    .of(
      yup.object({
        name: yup.string().required('Ingredient name is required'),
        amount: yup.string().required('Amount is required'),
        unit: yup.string(),
        order: yup.number(),
      })
    )
    .min(1, 'At least one ingredient is required')
    .required('Ingredients are required'),
  steps: yup
    .array()
    .of(
      yup.object({
        instruction: yup.string().min(10, 'Step must be at least 10 characters').required('Instruction is required'),
        order: yup.number().required(),
      })
    )
    .min(1, 'At least one step is required')
    .required('Steps are required'),
})

export const profileSchema = yup.object({
  first_name: yup
    .string()
    .max(150, 'First name must be less than 150 characters'),
  last_name: yup
    .string()
    .max(150, 'Last name must be less than 150 characters'),
  bio: yup
    .string()
    .max(500, 'Bio must be less than 500 characters'),
  website: yup
    .string()
    .url('Must be a valid URL')
    .nullable(),
  location: yup
    .string()
    .max(100, 'Location must be less than 100 characters'),
})

export const ratingSchema = yup.object({
  rating: yup
    .number()
    .min(1, 'Rating must be between 1 and 5')
    .max(5, 'Rating must be between 1 and 5')
    .required('Rating is required'),
  review: yup
    .string()
    .max(1000, 'Review must be less than 1000 characters'),
})

export const contactSchema = yup.object({
  name: yup
    .string()
    .min(2, 'Name must be at least 2 characters')
    .required('Name is required'),
  email: yup
    .string()
    .email('Invalid email address')
    .required('Email is required'),
  subject: yup
    .string()
    .min(5, 'Subject must be at least 5 characters')
    .max(200, 'Subject must be less than 200 characters')
    .required('Subject is required'),
  message: yup
    .string()
    .min(20, 'Message must be at least 20 characters')
    .max(2000, 'Message must be less than 2000 characters')
    .required('Message is required'),
})
