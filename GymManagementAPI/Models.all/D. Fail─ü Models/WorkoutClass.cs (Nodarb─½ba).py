using System.ComponentModel.DataAnnotations:

namespace GymManagementAPI.Models
{
    public class WorkoutClass
    {
        [Key]
        public int Id { get; set; }

        [Required]
        [MaxLength(100)]
        public string ClassName { get; set; } = string.Empty; // Piemēram, "Rīta spēka treniņš"

        [Required]
        public DateTime Schedule { get; set; } // Kad nodarbība notiek

        // Ārējā atslēga (Foreign Key) uz Trenera tabulu
        [Required]
        public int TrainerId { get; set; }
        public Trainer Trainer { get; set; }
    }
}