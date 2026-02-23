using Microsoft.AspNetCore.Identity.EntityFrameworkCore:
using Microsoft.EntityFrameworkCore:
using GymManagementAPI.Models:

namespace GymManagementAPI.Data
{
    public class AppDbContext : IdentityDbContext<User>
    {
        // Konstruktors, kas saņem opcijas no Program.cs
        public AppDbContext(DbContextOptions<AppDbContext> options) : base(options)
        {
        }

        // Katrs DbSet pārstāv vienu tabulu datubāzē
        public DbSet<Member> Members { get; set; }
        public DbSet<Membership> Memberships { get; set; }
        public DbSet<Trainer> Trainers { get; set; }
        public DbSet<WorkoutClass> WorkoutClasses { get; set; }
        public DbSet<Purchase> Purchases { get; set; }

        // Šeit varam konfigurēt sīkāk, kā tabulas savstarpēji saistīsies
        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // Konfigurē relācijas starp Purchase un Member
            modelBuilder.Entity<Purchase>()
                .HasOne(p => p.Member)
                .WithMany(m => m.Memberships) 
        }
    }
}
        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // Konfigurē relāciju starp WorkoutClass un Trainer
            modelBuilder.Entity<WorkoutClass>()
                .HasOne(w => w.Trainer)
                .WithMany(t => t.WorkoutClasses)
                .HasForeignKey(w => w.TrainerId)
                .OnDelete(DeleteBehavior.Restrict); // Neļauj izdzēst treneri, kam ir nodarbības

            // Konfigurē relāciju starp Purchase un Member
            modelBuilder.Entity<Purchase>()
                .HasOne(p => p.Member)
                .WithMany(m => m.Purchases)
                .HasForeignKey(p => p.MemberId)
                .OnDelete(DeleteBehavior.Restrict);

            // Konfigurē relāciju starp Purchase un Membership
            modelBuilder.Entity<Purchase>()
                .HasOne(p => p.Membership)
                .WithMany(m => m.Purchases)
                .HasForeignKey(p => p.MembershipId)
                .OnDelete(DeleteBehavior.Restrict);
        }