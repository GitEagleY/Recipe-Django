import { useForm } from 'react-hook-form'
import { yupResolver } from '@hookform/resolvers/yup'
import { contactSchema } from '../utils/validators'
import toast from 'react-hot-toast'

const ContactPage = () => {
  const {
    register,
    handleSubmit,
    reset,
    formState: { errors },
  } = useForm({
    resolver: yupResolver(contactSchema),
  })

  const onSubmit = async (data) => {
    // Simulate form submission
    console.log('Contact form data:', data)
    toast.success('Message sent successfully! We'll get back to you soon.')
    reset()
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="container-custom max-w-2xl">
        <h1 className="text-4xl font-bold text-center mb-8">Contact Us</h1>
        
        <div className="bg-white rounded-lg shadow-md p-8">
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
            <div>
              <label className="label">Name *</label>
              <input {...register('name')} type="text" className="input" />
              {errors.name && <p className="error-message">{errors.name.message}</p>}
            </div>

            <div>
              <label className="label">Email *</label>
              <input {...register('email')} type="email" className="input" />
              {errors.email && <p className="error-message">{errors.email.message}</p>}
            </div>

            <div>
              <label className="label">Subject *</label>
              <input {...register('subject')} type="text" className="input" />
              {errors.subject && <p className="error-message">{errors.subject.message}</p>}
            </div>

            <div>
              <label className="label">Message *</label>
              <textarea {...register('message')} rows={6} className="input" />
              {errors.message && <p className="error-message">{errors.message.message}</p>}
            </div>

            <button type="submit" className="w-full btn btn-primary">
              Send Message
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}

export default ContactPage