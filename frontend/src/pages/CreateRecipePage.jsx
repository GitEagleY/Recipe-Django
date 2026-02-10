import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useForm, useFieldArray } from 'react-hook-form'
import { yupResolver } from '@hookform/resolvers/yup'
import { recipeSchema } from '../utils/validators'
import recipeService from '../services/recipes'
import categoryService from '../services/categories'
import toast from 'react-hot-toast'

const CreateRecipePage = () => {
  const navigate = useNavigate()
  const [categories, setCategories] = useState([])
  const [tags, setTags] = useState([])
  const [isSubmitting, setIsSubmitting] = useState(false)

  const {
    register,
    control,
    handleSubmit,
    formState: { errors },
  } = useForm({
    resolver: yupResolver(recipeSchema),
    defaultValues: {
      ingredients: [{ name: '', amount: '', unit: '', order: 0 }],
      steps: [{ instruction: '', order: 1 }],
      servings: 4,
      difficulty: 'medium',
    },
  })

  const { fields: ingredientFields, append: appendIngredient, remove: removeIngredient } = useFieldArray({
    control,
    name: 'ingredients',
  })

  const { fields: stepFields, append: appendStep, remove: removeStep } = useFieldArray({
    control,
    name: 'steps',
  })

  useEffect(() => {
    loadCategoriesAndTags()
  }, [])

  const loadCategoriesAndTags = async () => {
    try {
      const [categoriesData, tagsData] = await Promise.all([
        categoryService.getAll(),
        categoryService.getTags(),
      ])
      setCategories(categoriesData)
      setTags(tagsData)
    } catch (error) {
      toast.error('Failed to load categories and tags')
    }
  }

  const onSubmit = async (data) => {
    try {
      setIsSubmitting(true)
      const formData = {
        ...data,
        ingredients: data.ingredients.map((ing, idx) => ({ ...ing, order: idx })),
        steps: data.steps.map((step, idx) => ({ ...step, order: idx + 1 })),
      }
      const recipe = await recipeService.create(formData)
      toast.success('Recipe created successfully!')
      navigate(`/recipes/${recipe.slug}`)
    } catch (error) {
      toast.error('Failed to create recipe')
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container-custom max-w-4xl">
        <h1 className="text-4xl font-bold mb-8">Create New Recipe</h1>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          {/* Basic Info */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold mb-4">Basic Information</h2>
            
            <div className="space-y-4">
              <div>
                <label className="label">Recipe Title *</label>
                <input {...register('title')} type="text" className="input" />
                {errors.title && <p className="error-message">{errors.title.message}</p>}
              </div>

              <div>
                <label className="label">Description *</label>
                <textarea {...register('description')} rows={4} className="input" />
                {errors.description && <p className="error-message">{errors.description.message}</p>}
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="label">Category *</label>
                  <select {...register('category_id')} className="input">
                    <option value="">Select Category</option>
                    {categories.map((cat) => (
                      <option key={cat.id} value={cat.id}>{cat.name}</option>
                    ))}
                  </select>
                  {errors.category_id && <p className="error-message">{errors.category_id.message}</p>}
                </div>

                <div>
                  <label className="label">Difficulty *</label>
                  <select {...register('difficulty')} className="input">
                    <option value="easy">Easy</option>
                    <option value="medium">Medium</option>
                    <option value="hard">Hard</option>
                  </select>
                  {errors.difficulty && <p className="error-message">{errors.difficulty.message}</p>}
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <label className="label">Prep Time (minutes) *</label>
                  <input {...register('prep_time')} type="number" className="input" />
                  {errors.prep_time && <p className="error-message">{errors.prep_time.message}</p>}
                </div>

                <div>
                  <label className="label">Cook Time (minutes) *</label>
                  <input {...register('cook_time')} type="number" className="input" />
                  {errors.cook_time && <p className="error-message">{errors.cook_time.message}</p>}
                </div>

                <div>
                  <label className="label">Servings *</label>
                  <input {...register('servings')} type="number" className="input" />
                  {errors.servings && <p className="error-message">{errors.servings.message}</p>}
                </div>
              </div>
            </div>
          </div>

          {/* Ingredients */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-2xl font-semibold">Ingredients</h2>
              <button
                type="button"
                onClick={() => appendIngredient({ name: '', amount: '', unit: '' })}
                className="btn btn-sm btn-outline"
              >
                Add Ingredient
              </button>
            </div>

            <div className="space-y-3">
              {ingredientFields.map((field, index) => (
                <div key={field.id} className="flex gap-2 items-start">
                  <input
                    {...register(`ingredients.${index}.amount`)}
                    placeholder="Amount"
                    className="input flex-1"
                  />
                  <input
                    {...register(`ingredients.${index}.unit`)}
                    placeholder="Unit"
                    className="input flex-1"
                  />
                  <input
                    {...register(`ingredients.${index}.name`)}
                    placeholder="Ingredient name"
                    className="input flex-[2]"
                  />
                  <button
                    type="button"
                    onClick={() => removeIngredient(index)}
                    className="btn btn-sm btn-ghost text-red-600"
                  >
                    Remove
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* Steps */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-2xl font-semibold">Instructions</h2>
              <button
                type="button"
                onClick={() => appendStep({ instruction: '' })}
                className="btn btn-sm btn-outline"
              >
                Add Step
              </button>
            </div>

            <div className="space-y-3">
              {stepFields.map((field, index) => (
                <div key={field.id} className="flex gap-2 items-start">
                  <span className="flex-shrink-0 w-8 h-8 bg-primary-500 text-white rounded-full flex items-center justify-center font-semibold">
                    {index + 1}
                  </span>
                  <textarea
                    {...register(`steps.${index}.instruction`)}
                    placeholder="Step instruction"
                    rows={2}
                    className="input flex-1"
                  />
                  <button
                    type="button"
                    onClick={() => removeStep(index)}
                    className="btn btn-sm btn-ghost text-red-600"
                  >
                    Remove
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* Submit */}
          <div className="flex gap-4">
            <button
              type="submit"
              disabled={isSubmitting}
              className="btn btn-primary flex-1"
            >
              {isSubmitting ? 'Creating...' : 'Create Recipe'}
            </button>
            <button
              type="button"
              onClick={() => navigate(-1)}
              className="btn btn-outline"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default CreateRecipePage