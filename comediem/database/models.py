# Imported Libraries
from sqlalchemy import (
    Boolean,
    Column,
    DateTime, 
    Float,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer, 
    Numeric,
    String,
    Table,
    Text,
    UniqueConstraint
)
from sqlalchemy.orm import declarative_base, relationship

# Sqlalchemy base class
Base = declarative_base()

# VenueModel
class VenueModel(Base):
    __tablename__ = "venues_table" # maps to table name in database
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    address = Column(String(100), nullable=False)
    neighborhood = Column(String(50))
    room = Column(String(50))
    latitude = Column(Float)
    longitude = Column(Float)

# ComedianModel
class ComedianModel(Base):
    __tablename__ = "comedians_table" #map to table name in database
    id = Column(Integer, primary_key=True)
    show = relationship("ShowModel", secondary="lineup_comedians_table")
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=True)



# ShowModel
class ShowModel(Base):
    __tablename__ = "shows_table" # maps to table name in database
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    dt = Column(DateTime, nullable=False)
    venue_id = Column(Integer, ForeignKey("venues_table.id"))
    venue = relationship("VenueModel")
    lineup_id = Column(Integer, nullable=False, index=True)
    comedians = relationship("ComedianModel", secondary="lineup_comedians_table")
    price = Column(Numeric(5,2))
    comment = Column(Text)
    promo = Column(String(20))
    tickets_link = Column(Text)
    two_drink_min = Column(Boolean)
    album_recording = Column(Boolean)
    and_more = Column(Boolean)
    sold_out = Column(Boolean)
    headliner = Column(Boolean)
    hosted_by = Column(Boolean)
    favorite_show = Column(Boolean)
    # __table_args__ = (UniqueConstraint("lineup_id", name="idx_lineup_id"),)
    # UniqueConstraint("lineup_id")
    Index("idx_lineup_id", "lineup_id", unique=True)
# Index("idx_lineup_id", shows_table.c.lineup_id)

# Association Table - Lineups to Comedians
# lineup_comedians_table = Table(
#     "lineup_comedians_table", #map to table name in database
#     Base.metadata,
#     Column("lineup_id", ForeignKey("shows_table.lineup_id")),
#     Column("comedian_id", ForeignKey("comedians_table.id")),
#     UniqueConstraint("lineup_id", "comedian_id")
# )
class LineupComediansModel(Base):
    __tablename__ = "lineup_comedians_table"
    l_id = Column(Integer, primary_key=True, nullable=False)
    c_id = Column(Integer, ForeignKey(ComedianModel.id), primary_key=True)
    __table_args__ = (
        ForeignKeyConstraint(
            ["l_id"],
            ["shows_table.lineup_id"],
        ),
    )