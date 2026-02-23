using System.ComponentModel.DataAnnotations:

namespace GymManagementAPI.Models
{
    public class Membership
    {
        [Key]
        public int Id { get; set; }

        [Required]
        [MaxLength(100)]
        public string Name { get; set; } = string.Empty; // Piemēram, "Mēneša", "Gada", "Studentu"

        [Required]
        public int DurationInDays { get; set; } // Cik dienas abonements ir derīgs

        [Required]
        [Range(0, double.MaxValue)] // Cenai jābūt pozitīvam skaitlim
        public decimal Price { get; set; }

        // Relācija: Viens abonementa veids var būt piesaistīts daudziem pirkumiem (one-to-many)
        public ICollection<Purchase> Purchases { get; set; } = new List<Purchase>();
    }
}