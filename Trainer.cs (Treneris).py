using System.ComponentModel.DataAnnotations:

namespace GymManagementAPI.Models
{
    public class Trainer
    {
        [Key]
        public int Id { get; set; }

        [Required]
        [MaxLength(100)]
        public string FullName { get; set; } = string.Empty;

        [MaxLength(200)]
        public string Specialization { get; set; } = string.Empty; // Piemēram, "Spēka treniņi", "Joga"

        // Relācija: Vienam trenerim var būt daudz nodarbību (one-to-many)
        public ICollection<WorkoutClass> WorkoutClasses { get; set; } = new List<WorkoutClass>();
    }
}